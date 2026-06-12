-- Tắt hoàn toàn tính năng Transaction của dbt khi chạy trên StarRocks
-- để tránh lỗi "Explicit transaction only support..."

{% macro starrocks__begin() %}
    -- no-op
{% endmacro %}

{% macro starrocks__commit() %}
    -- no-op
{% endmacro %}

{% macro default__begin() %}
    -- no-op
{% endmacro %}

{% macro default__commit() %}
    -- no-op
{% endmacro %}
