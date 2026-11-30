# Tạo app/data/cdtop.json: ~30.000 từ ghép ngoài HSK thông dụng nhất (từ điển mở rộng cd/), chỉ gồm {từ: pinyin}.
# Mục Dịch dùng file nhỏ này để tách từ + pinyin ngay, không phải tải từng phần từ điển lớn (nhanh hơn nhiều).
import json, glob, os
root = os.path.join(os.path.dirname(__file__), '..', 'app', 'data')
words = {}
for f in glob.glob(os.path.join(root, 'cd', '*.json')):
    for k, v in json.load(open(f, encoding='utf-8')).items():
        if isinstance(v, list) and len(k) >= 2 and v[1]: words[k] = (v[1], v[2][0][1])
top = sorted(words.items(), key=lambda x: x[1][0])[:30000]
json.dump({k: v[1] for k, v in top}, open(os.path.join(root, 'cdtop.json'), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(top))
