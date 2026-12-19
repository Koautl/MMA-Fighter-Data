const fs = require('node:fs');
const path = require('node:path');

const datasetPath = path.join(__dirname, '..', 'fighters.json');
const fighters = JSON.parse(fs.readFileSync(datasetPath, 'utf8'));

console.log(`records: ${fighters.length}`);
console.log(JSON.stringify(fighters[0], null, 2));
