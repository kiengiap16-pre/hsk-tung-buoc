// Kiểm tra dịch tên với các tên mẫu (build/name_cases.json; 21 tên đầu do Kien gửi ngày 2026-11-30).
// Chạy: node build/test_names.js
const fs = require("fs"), path = require("path");
require(path.join(__dirname, "../app/names.js"));
const NM = globalThis.HSKNames;
const N = NM.prep(JSON.parse(fs.readFileSync(path.join(__dirname, "../app/data/names.json"), "utf8")));
const cases = JSON.parse(fs.readFileSync(path.join(__dirname, "name_cases.json"), "utf8"));
let bad = 0;
for (const [vn, han, py] of cases){
  const parts = NM.parse(N, vn, true), pick = parts ? parts.map(x => x.o[0]) : [];
  const gotH = pick.map(x => x.h).join(""), gotP = parts ? NM.py(pick) : "";
  const ok = gotH === han && gotP === py; if (!ok) bad++;
  console.log(`${ok ? "✓" : "✗"} ${vn.padEnd(24)} ${gotH} ${gotP}${ok ? "" : `   (mẫu: ${han} ${py})`}`);
}
console.log(`\n${cases.length - bad}/${cases.length} tên đúng mẫu`);
process.exit(bad ? 1 : 0);
