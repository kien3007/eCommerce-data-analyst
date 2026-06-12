-- Bài test này đảm bảo rằng không có ngày nào bị ghi nhận doanh thu âm.
-- Nếu query này trả về dù chỉ 1 dòng, lệnh `dbt test` sẽ báo lỗi ngay lập tức.

SELECT
    order_date,
    total_revenue
FROM {{ ref('mart_daily_sales') }}
WHERE total_revenue < 0
