/**
 * Optimized module with robust error handling and resource cleanup.
 */

const fs = require('fs');
const path = require('path');

const downloadDir = '/storage/emulated/0/Download';
const query1 = '1003';
const keywords = ['neural', 'network', 'nnad', 'astral', 'bloom', 'tensor', '1003'];

try {
    const files = fs.readdirSync(downloadDir);
    console.log(`Scanning ${files.length} files in ${downloadDir}...`);
    
    for (const file of files) {
        const filePath = path.join(downloadDir, file);
        try {
            const stat = fs.statSync(filePath);
            if (stat.isFile()) {
                // Read text-based files
                const ext = path.extname(file).toLowerCase();
                if (['.txt', '.md', '.json', '.mht', '.sh', '.js', '.py', '.jinja', '.gbnf', '.toml', '.yml'].includes(ext) || ext === '') {
                    const content = fs.readFileSync(filePath, 'utf8');
                    let matched = false;
                    const matches = [];
                    
                    for (const kw of keywords) {
                        const regex = new RegExp(kw, 'gi');
                        let match;
                        while ((match = regex.exec(content)) !== null) {
                            matched = true;
                            const start = Math.max(0, match.index - 50);
                            const end = Math.min(content.length, match.index + 50);
                            matches.push({
                                keyword: kw,
                                snippet: content.substring(start, end).replace(/\s+/g, ' ')
                            });
                            if (matches.length >= 5) break;
                        }
                    }
                    
                    if (matched || file.toLowerCase().includes('1003') || file.toLowerCase().includes('neural')) {
                        console.log(`\n=== FILE: ${file} (${stat.size} bytes) ===`);
                        if (content.toLowerCase().includes('1003')) {
                            console.log('>>> FOUND EXACT MATCH FOR "1003" IN CONTENT! <<<');
                        }
                        matches.slice(0, 3).forEach(m => {
                            console.log(`  [Keyword: ${m.keyword}] ...${m.snippet}...`);
                        });
                    }
                }
            }
        } catch (e) {
            // skip unreadable files
        }
    }
} catch (err) {
    console.error('Error scanning downloads:', err);
}
