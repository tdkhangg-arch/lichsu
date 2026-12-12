# U40: kênh bóc tách khí tài (tiếng Việt)

Tập 2: "Hai tầng khóa biển" (Bastion-P và Trường Sơn VCS-01). Kịch bản v2: `kich-ban-bastion-truongson-v2.md`.

## Thumbnail
- `thumbnail-a.png`: tên hai tổ hợp (BASTION-P + TRƯỜNG SƠN VCS-01), dòng phụ "Siêu thanh nhập khẩu · Cận âm tự chủ".
- `thumbnail-b.png`: con số "300 KM + 80 KM".
- Vẽ bằng code (`thumbnail.js`): bản đồ bờ biển Natural Earth (gói `world-atlas`), vòng tầm bắn đúng tỉ lệ
  (300 km quanh Bình Thuận; 80 km minh họa dọc bờ), vệt tên lửa bẻ góc 90°. Màu theo kịch bản:
  Bastion-P vàng cam, Trường Sơn xanh ngọc.

Chạy lại:
```
mkdir -p /tmp/u40 && cd /tmp/u40 && npm init -y && npm i world-atlas@2.0.2 topojson-client@3.1.0
cd <repo> && NODE_PATH=/tmp/u40/node_modules:$(npm root -g) node u40/thumbnail.js a
```
