import pymysql
conn = pymysql.connect(host='127.0.0.1', port=9030, user='root', password='', database='thelook', autocommit=True)
c = conn.cursor()
try:
    c.execute('STOP ROUTINE LOAD FOR load_order_items;')
except: pass
try:
    c.execute('STOP ROUTINE LOAD FOR load_events;')
except: pass

c.execute("""
    CREATE ROUTINE LOAD thelook.load_order_items ON order_items
    PROPERTIES ("format" = "json", "strip_outer_array" = "false")
    FROM KAFKA ("kafka_broker_list" = "kafka:29092", "kafka_topic" = "thelook2.public.order_items", "property.kafka_default_offsets" = "OFFSET_BEGINNING");
""")
c.execute("""
    CREATE ROUTINE LOAD thelook.load_events ON events
    PROPERTIES ("format" = "json", "strip_outer_array" = "false")
    FROM KAFKA ("kafka_broker_list" = "kafka:29092", "kafka_topic" = "thelook2.public.events", "property.kafka_default_offsets" = "OFFSET_BEGINNING");
""")
print("Recreated order_items and events")
