/**
 * Optimized module with robust error handling and resource cleanup.
 */

const fs = require('fs');
const path = require('path');

function searchDir(dir) {
    try {
        const entries = fs.readdirSync(dir, { withFileTypes: true });
        for (const entry of entries) {
            const fullPath = path.join(dir, entry.name);
            if (entry.isDirectory()) {
                // skip node_modules, .git, etc.
                if (['node_modules', '.git', '.npm', '.config'].includes(entry.name)) continue;
                searchDir(fullPath);
            } else if (entry.isFile()) {
                const ext = path.extname(entry.name).toLowerCase();
                if (['.txt', '.md', '.json', '.mht', '.sh', '.js', '.py'].includes(ext) || ext === '') {
                    try {
                        const content = fs.readFileSync(fullPath, 'utf8');
                        if (content.includes('1003') || entry.name.includes('1003')) {
                            console.log(`FOUND "1003" in: ${fullPath}`);
                        }
                    } catch (e) {}
                }
            }
        }
    } catch (e) {}
}

console.log('Searching /storage/emulated/0/Download and workspace for "1003"...');
searchDir('/storage/emulated/0/Download');
searchDir('/data/data/com.termux/files/home');
