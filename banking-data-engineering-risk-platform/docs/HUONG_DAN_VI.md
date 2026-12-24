# Hướng dẫn thực hành

1. Clone repository, mở thư mục dự án, tạo môi trường ảo, cài requirements.
2. Chạy pipeline.py; xem work/raw và mở DB bằng SQLite viewer.
3. Đọc schema.sql/marts.sql: hiểu grain, khóa, dòng tiền và số dư.
4. Kiểm tra batch 2: 100 replay và 3 lỗi cố ý; đối soát net flow và FK.
5. Chạy unittest rồi dashboard.py; mở reports/dashboard.svg.
6. Import CSV vào Power BI theo POWER_BI.md nếu có Desktop; tự kiểm tra DAX.
7. Luyện interview: retry, late arrival, idempotency, quarantine, S3/NiFi/Redshift, phân quyền.
8. CV: “Built a reproducible synthetic banking ETL lab with SQLite/Python, reconciliation, 8 passing tests and risk marts.” Không ghi cloud production hay KPI ngân hàng thật.
