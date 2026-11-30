// Dịch họ tên tiếng Việt sang chữ Hán + pinyin. Dùng chung cho web (index.html) và bài kiểm tra (build/test_names.js).
// Dữ liệu: data/names.json do build/names.py tạo: sur = họ, giv = tên đệm + tên, hv = dự phòng theo âm Hán Việt.
// Mỗi phương án: [chữ Hán, pinyin, nghĩa Việt, nghĩa Anh]; trong cùng một âm, phương án đứng trước là phổ biến hơn.
(function(G){
  const unacc = t => (t || "").normalize("NFD").replace(/[̀-ͯ]/g, "").replace(/đ/g, "d").replace(/Đ/g, "D").toLowerCase();
  // chuẩn hoá cách bỏ dấu kiểu cũ (hoà → hòa, thuý → thúy) để so khớp với bảng
  const norm = t => { t = t.normalize("NFC").toLowerCase();
    const m = {"oà":"òa","oá":"óa","oả":"ỏa","oã":"õa","oạ":"ọa","uỳ":"ùy","uý":"úy","uỷ":"ủy","uỹ":"ũy","uỵ":"ụy"};
    for (const a in m) if (t.endsWith(a)) return t.slice(0, -2) + m[a]; return t; };
  const cap = p => p.charAt(0).toUpperCase() + p.slice(1);
  // thêm chỉ mục không dấu: N.U[bảng][khoá không dấu] = các âm có dấu theo thứ tự trong bảng
  function prep(N){ N.U = {};
    for (const t of ["sur", "giv", "hv"]){ const m = N.U[t] = {}; for (const k in N[t] || {}){ const u = unacc(k); (m[u] ||= []).includes(k) || m[u].push(k); } }
    return N; }
  // các phương án chữ Hán cho một âm tiết; first = đang ở vị trí họ.
  // Tên gõ có dấu: mỗi âm chỉ lấy chữ đúng y âm đã gõ (An chỉ ra 安…, không lẫn Ân/Ấn).
  // Cả tên gõ không dấu: không biết dấu nên xếp theo thứ tự phổ biến trong bảng (thi → Thị trước Thi).
  function opts(N, tok, first, typedAccents){
    const k = norm(tok), plain = unacc(k) === k;
    const order = first ? ["sur", "giv", "hv"] : ["giv", "sur", "hv"], out = [], seen = new Set();
    // gõ có dấu (kể cả âm không dấu như "An" trong "Nguyễn Văn An"): chỉ dùng đúng âm đã gõ
    const keys = t => !plain || typedAccents ? [k] : N.U[t][k] || [];
    for (const t of order) for (const key of keys(t)) for (const o of N[t][key] || []){
      if (seen.has(o[0])) continue; seen.add(o[0]);
      out.push({h: o[0], p: o[1], vi_m: o[2], en_m: o[3], vi: key, sur: t === "sur", tab: t !== "hv",
        // âm chỉ có trong bảng họ (vd Huỳnh ở giữa tên) thì coi là họ thứ hai
        sur2: !first && t === "sur" && !(N.giv[key])}); }
    return out;
  }
  // Danh sách âm tiết + phương án nếu chuỗi trông như họ tên tiếng Việt, không thì null.
  // weak = true: vẫn dịch khi âm đầu không có trong bảng họ (dịch theo âm Hán Việt)
  function parse(N, q, weak){
    let toks = q.trim().split(/\s+/);
    if (toks.length < 2 || toks.length > 6 || !toks.every(t => /^[a-zA-Zà-ỹÀ-ỸđĐ]+$/.test(t))) return null;
    const two = toks.length >= 3 && toks[0] + " " + toks[1], tk = two && norm(two); // họ kép: Âu Dương, Tôn Thất…
    if (two && (N.sur[tk] || (unacc(tk) === tk && N.U.sur[tk]))) toks = [two, ...toks.slice(2)];
    const acc = toks.some(t => unacc(t) !== t.toLowerCase()), o = toks.map((t, i) => opts(N, t, i === 0, acc));
    if (!o.every(x => x.length)) return null;
    const strong = o[0][0].sur && o.slice(1).filter(x => !x[0].tab).length <= 1;
    if (!strong && !weak) return null;
    const parts = toks.map((t, i) => ({t, o: o[i]})); parts.weak = !strong; return parts;
  }
  // Pinyin kiểu tên người: họ viết riêng; 氏 (Thị) và họ thứ hai (vd Huỳnh) viết riêng; các âm còn lại của tên viết liền,
  // thêm ' trước âm bắt đầu bằng a/o/e; viết hoa chữ đầu mỗi nhóm. Vd: Ruǎn Shì Qīngshū, Ruǎn Huáng Zhúwēi, Zhū Bǎo'ān
  function py(pick){
    const groups = [[pick[0]]];
    pick.slice(1).forEach((c, i) => {
      const alone = c.h === "氏" || c.sur2, prev = groups[groups.length - 1];
      if (alone || groups.length === 1 || prev.alone) { const g = [c]; g.alone = alone; groups.push(g); } else prev.push(c);
    });
    return groups.map(g => cap(g.map((c, i) => { const p = c.p.toLowerCase(); return (i && /^[aāáǎàoōóǒòeēéěè]/.test(p) ? "'" : "") + p; }).join(""))).join(" ");
  }
  G.HSKNames = {unacc, norm, cap, prep, opts, parse, py};
})(typeof window !== "undefined" ? window : globalThis);
