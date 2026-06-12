import pymysql
import time

# Chờ StarRocks khởi động hoàn tất (đặc biệt là bản all-in-one có thể mất vài chục giây)

connected = False
for i in range(10):
    try:
        conn = pymysql.connect(
            host='127.0.0.1',
            port=9030,
            user='root',
            password='',
            charset='utf8mb4',
            autocommit=True
        )
        connected = True
        break
    except Exception as e:
        time.sleep(5)

if not connected:
    exit(1)

cursor = conn.cursor()

# 1. Tạo Database
cursor.execute("CREATE DATABASE IF NOT EXISTS thelook;")
cursor.execute("USE thelook;")

# 2. Định nghĩa Schema cho các bảng (Sử dụng Primary Key Engine để hỗ trợ UPSERT)
tables = {
    "users": """
        CREATE TABLE IF NOT EXISTS users (
            id INT,
            first_name VARCHAR(100),
            last_name VARCHAR(100),
            email VARCHAR(200),
            age INT,
            gender VARCHAR(20),
            state VARCHAR(100),
            street_address VARCHAR(255),
            postal_code VARCHAR(50),
            city VARCHAR(100),
            country VARCHAR(100),
            latitude DOUBLE,
            longitude DOUBLE,
            traffic_source VARCHAR(100),
            created_at DATETIME
        ) ENGINE=OLAP
        PRIMARY KEY (id)
        DISTRIBUTED BY HASH(id) BUCKETS 3;
    """,
    "products": """
        CREATE TABLE IF NOT EXISTS products (
            id INT,
            cost DOUBLE,
            category VARCHAR(100),
            name VARCHAR(255),
            brand VARCHAR(100),
            retail_price DOUBLE,
            department VARCHAR(50),
            sku VARCHAR(100),
            distribution_center_id INT
        ) ENGINE=OLAP
        PRIMARY KEY (id)
        DISTRIBUTED BY HASH(id) BUCKETS 3;
    """,
    "orders": """
        CREATE TABLE IF NOT EXISTS orders (
            order_id INT,
            user_id INT,
            status VARCHAR(50),
            gender VARCHAR(20),
            created_at DATETIME,
            returned_at DATETIME,
            shipped_at DATETIME,
            delivered_at DATETIME,
            num_of_item INT
        ) ENGINE=OLAP
        PRIMARY KEY (order_id)
        DISTRIBUTED BY HASH(order_id) BUCKETS 3;
    """,
    "order_items": """
        CREATE TABLE IF NOT EXISTS order_items (
            id INT,
            order_id INT,
            user_id INT,
            product_id INT,
            inventory_item_id INT,
            status VARCHAR(50),
            created_at DATETIME,
            shipped_at DATETIME,
            delivered_at DATETIME,
            returned_at DATETIME,
            sale_price DOUBLE
        ) ENGINE=OLAP
        PRIMARY KEY (id)
        DISTRIBUTED BY HASH(id) BUCKETS 3;
    """,
    "events": """
        CREATE TABLE IF NOT EXISTS events (
            id INT,
            user_id INT,
            sequence_number INT,
            session_id VARCHAR(100),
            created_at DATETIME,
            ip_address VARCHAR(100),
            city VARCHAR(100),
            state VARCHAR(100),
            postal_code VARCHAR(50),
            browser VARCHAR(100),
            traffic_source VARCHAR(100),
            uri VARCHAR(255),
            event_type VARCHAR(100)
        ) ENGINE=OLAP
        PRIMARY KEY (id)
        DISTRIBUTED BY HASH(id) BUCKETS 3;
    """
}

# Tạo bảng
for table_name, ddl in tables.items():
    try:
        cursor.execute(ddl)
    except Exception as e:
        print(f"Lỗi tạo bảng {table_name}: {e}")

# 3. Tạo Routine Load để hút dữ liệu từ Kafka
# Cấu hình "format" = "json" vì Debezium đã được cấu hình ExtractNewRecordState (unwrap)
# Cấu hình "property.kafka_default_offsets" = "OFFSET_BEGINNING" để hút từ đầu
routine_loads = [
    "users", "products", "orders", "order_items", "events"
]

for table in routine_loads:
    job_name = f"load_{table}"
    # Xóa job cũ nếu có
    try:
        cursor.execute(f"STOP ROUTINE LOAD FOR {job_name};")
    except:
        pass
    
    routine_ddl = f"""
        CREATE ROUTINE LOAD thelook.{job_name} ON {table}
        PROPERTIES
        (
            "format" = "json",
            "strip_outer_array" = "false"
        )
        FROM KAFKA
        (
            "kafka_broker_list" = "kafka:29092",
            "kafka_topic" = "thelook2.public.{table}",
            "property.kafka_default_offsets" = "OFFSET_BEGINNING"
        );
    """
    try:
        cursor.execute(routine_ddl)
        print(f"  - Đã tạo Routine Load '{job_name}' lắng nghe topic 'thelook.public.{table}'.")
    except Exception as e:
        if "already exists" not in str(e):
            print(f"  - Lỗi tạo Routine Load {job_name}: {e}")