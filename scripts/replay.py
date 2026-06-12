import pandas as pd
import time
from sqlalchemy import create_engine
import threading
import sys
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
def get_path(filename):
    return os.path.join(BASE_DIR, 'datasets', filename)

# Chuỗi kết nối tới PostgreSQL (chạy trên localhost qua port 5432)
DB_URL = "postgresql://thelook:thelook_password@localhost:5432/thelook"
engine = create_engine(DB_URL)

def load_full_table(csv_path, table_name):
    df = pd.read_csv(csv_path)
    df.to_sql(table_name, engine, if_exists='replace', index=False)

def stream_table(csv_path, table_name, chunk_size=50, sleep_time=1.0):
    
    # Sử dụng chunksize để không load toàn bộ file lớn vào RAM
    df_iterator = pd.read_csv(csv_path, chunksize=chunk_size)
    
    try:
        # Khởi tạo bảng với chunk đầu tiên (replace)
        first_chunk = next(df_iterator)
        first_chunk.to_sql(table_name, engine, if_exists='replace', index=False)
        
        # Stream các chunk tiếp theo (append)
        for chunk in df_iterator:
            chunk.to_sql(table_name, engine, if_exists='append', index=False)
            time.sleep(sleep_time)
    except Exception as e:
        print("Failed to stream data")

if __name__ == "__main__":
    try:
        # 1. BOOTSTRAP: Nạp dữ liệu tĩnh (Users, Products)
        load_full_table(get_path('thelook_ecommerce.users.csv'), 'users')
        load_full_table(get_path('thelook_ecommerce.products.csv'), 'products')
        
        # 2. STREAMING: Bắn sự kiện Orders, Order_Items, Events liên tục
        
        # Chạy 3 luồng (threads) song song để đẩy data vào 3 bảng cùng lúc
        t1 = threading.Thread(target=stream_table, args=(get_path('thelook_ecommerce.orders.csv'), 'orders', 20, 1.0))
        t2 = threading.Thread(target=stream_table, args=(get_path('thelook_ecommerce.order_items.csv'), 'order_items', 40, 1.0))
        t3 = threading.Thread(target=stream_table, args=(get_path('thelook_ecommerce.events.csv'), 'events', 100, 1.0))
        
        t1.start()
        t2.start()
        t3.start()
        
        # Giữ script chạy
        t1.join()
        t2.join()
        t3.join()
        
    except KeyboardInterrupt:
        print("Data Replay stopped.")
        sys.exit(0)