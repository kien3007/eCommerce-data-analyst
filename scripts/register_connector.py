import json
import urllib.request
import urllib.error

url = "http://localhost:8083/connectors"
headers = {'Content-Type': 'application/json'}

try:
    # Đọc cấu hình từ file JSON
    import os
    config_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'infrastructure', 'debezium-postgres.json')
    with open(config_path, 'r', encoding='utf-8') as f:
        config_data = json.load(f)
    
    # Chuẩn bị request POST tới Kafka Connect
    req = urllib.request.Request(
        url, 
        data=json.dumps(config_data).encode('utf-8'), 
        headers=headers, 
        method='POST'
    )
        
    # Gửi request
    with urllib.request.urlopen(req) as response:
        if response.status in [200, 201]:
            print("Phản hồi từ server:", json.loads(response.read().decode('utf-8')))
        else:
            print("Status Code:", response.status)

except urllib.error.HTTPError as e:
    error_msg = e.read().decode('utf-8')
    if "already exists" in error_msg:
        print("Connector này đã tồn tại trên hệ thống. Hãy xóa connector cũ trên Kafka UI (http://localhost:8080) rồi chạy lại script này.")
    else:
        print("LỖI TỪ KAFKA CONNECT:", error_msg)
except Exception as ex:
    print("LỖI HỆ THỐNG:", ex)
