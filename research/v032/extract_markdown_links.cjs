const fs = require('node:fs');
const { marked } = require('marked');

function links(markdown) {
  // The manuscript uses both dollar and backslash-delimited TeX. TeX
  // operator arguments such as D[L](rho) are not Markdown file links.
  const text = markdown
    .replace(/\$\$[\s\S]*?\$\$/g, 'MATH')
    .replace(/\$[^\n$]+?\$/g, 'MATH')
    .replace(/\\\[[\s\S]*?\\\]/g, 'MATH')
    .replace(/\\\([\s\S]*?\\\)/g, 'MATH');
  const result = [];
  marked.walkTokens(marked.lexer(text), (token) => {
    if (token.type === 'link' || token.type === 'image') result.push(token.href);
  });
  return result;
}

if (require.main === module) {
  const paths = JSON.parse(fs.readFileSync(0, 'utf8'));
  const result = Object.fromEntries(paths.map(p => [p, links(fs.readFileSync(p, 'utf8'))]));
  process.stdout.write(JSON.stringify(result));
}

module.exports = { links };
