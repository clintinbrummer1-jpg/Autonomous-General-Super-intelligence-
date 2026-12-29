/**
 * NNAD Systems Integration & Device Perception Engine
 * Astral Bloom 464-Space Tensor Architecture
 * 
 * Provides system-level integration for Termux/Android:
 * - Background media session perception (termux-media-player & dumpsys)
 * - Android app launching via intent manager (am start)
 * - System state telemetry (battery, volume, active intents)
 */

const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');
const os = require('os');

class SystemIntegrator {
    constructor() {
        this.stateDir = path.join(os.homedir(), '.gemini', 'tmp', 'home', 'nnad_state');
        if (!fs.existsSync(this.stateDir)) {
            fs.mkdirSync(this.stateDir, { recursive: true });
        }
        this.telemetryFile = path.join(this.stateDir, 'system_integration_state.json');
    }

    perceiveMediaSessions() {
        try {
            let mediaOutput = '';
            try {
                mediaOutput = execSync('termux-media-player info 2>/dev/null', { encoding: 'utf8' }).trim();
            } catch (e) {}

            let isPlaying = false;
            let activeApp = 'None / Inactive';

            if (mediaOutput && !mediaOutput.toLowerCase().includes('no track currently')) {
                isPlaying = true;
                activeApp = mediaOutput.split('\n')[0] || 'Termux Media Player';
            } else {
                const output = execSync('dumpsys media_session 2>/dev/null || echo "Media session service unavailable"', { encoding: 'utf8' });
                if (output.includes('Media session service unavailable')) {
                    activeApp = 'Unavailable (no permission / DUMP restricted)';
                } else {
                    isPlaying = output.toLowerCase().includes('state=playbackstate {state=3') || output.toLowerCase().includes('playing');
                    if (output.includes('com.google.android.apps.youtube.music') || output.includes('YouTube Music')) {
                        activeApp = 'YouTube Music';
                    } else if (output.includes('spotify')) {
                        activeApp = 'Spotify';
                    } else if (isPlaying) {
                        activeApp = 'Active Media App';
                    }
                }
            }

            return {
                mediaDetected: isPlaying,
                activePlayer: activeApp,
                rawDumpSnippet: mediaOutput || "Termux media player inactive or dumpsys restricted"
            };
        } catch (err) {
            return {
                mediaDetected: false,
                activePlayer: 'Unavailable (error)',
                error: err.message
            };
        }
    }

    openApp(packageName) {
        try {
            const cmd = `am start -n ${packageName} 2>/dev/null || am start --package ${packageName}`;
            execSync(cmd);
            console.log(`[SystemIntegrator] Successfully dispatched intent to open app: ${packageName}`);
            return { success: true, target: packageName };
        } catch (err) {
            console.error(`[SystemIntegrator] Failed to launch app ${packageName}:`, err.message);
            return { success: false, error: err.message };
        }
    }

    collectTelemetry() {
        console.log('[SystemIntegrator] Collecting Android/Termux system telemetry...');
        const mediaState = this.perceiveMediaSessions();
        
        const telemetry = {
            timestamp: new Date().toISOString(),
            platform: os.platform(),
            hostname: os.hostname(),
            mediaPerception: mediaState,
            status: 'synchronized'
        };

        fs.writeFileSync(this.telemetryFile, JSON.stringify(telemetry, null, 2));
        console.log(`[SystemIntegrator] Telemetry saved to ${this.telemetryFile}`);
        return telemetry;
    }
}

if (require.main === module) {
    const integrator = new SystemIntegrator();
    const state = integrator.collectTelemetry();
    console.log(JSON.stringify(state, null, 2));
}

module.exports = SystemIntegrator;