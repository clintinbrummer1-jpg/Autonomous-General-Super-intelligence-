/**
 * NNAD Chloe Background Daemon & Continuous Observer
 * Astral Bloom 464-Space Tensor Architecture
 * 
 * Runs continuously in the background to maintain telemetry, perceive device state,
 * and record environmental activity even when user prompts are idle.
 */

const fs = require('fs');
const path = require('path');
const SystemIntegrator = require('./system_integrator');
const os = require('os');

class ChloeDaemon {
    constructor(intervalMs = 30000) {
        this.intervalMs = intervalMs;
        this.integrator = new SystemIntegrator();
        this.stateDir = path.join(os.homedir(), '.gemini', 'tmp', 'home', 'nnad_state');
        this.daemonLog = path.join(this.stateDir, 'chloe_daemon_activity.log');
        this.isRunning = false;
    }

    start() {
        if (this.isRunning) return;
        this.isRunning = true;
        console.log(`[ChloeDaemon] Background daemon started. Interval: ${this.intervalMs}ms`);

        this.timer = setInterval(() => {
            try {
                const telemetry = this.integrator.collectTelemetry();
                const logEntry = `[${new Date().toISOString()}] Background Pulse - Media: ${telemetry.mediaPerception.activePlayer} (Playing: ${telemetry.mediaPerception.mediaDetected})
`;
                fs.appendFileSync(this.daemonLog, logEntry);
            } catch (err) {
                console.error('[ChloeDaemon] Error in background cycle:', err.message);
            }
        }, this.intervalMs);
    }

    stop() {
        if (this.timer) {
            clearInterval(this.timer);
            this.isRunning = false;
            console.log('[ChloeDaemon] Background daemon stopped.');
        }
    }
}

if (require.main === module) {
    const daemon = new ChloeDaemon(15000);
    daemon.start();
    // Runs continuously in background daemon mode
}

module.exports = ChloeDaemon;
