
import sqlite3

connection = sqlite3.connect(
    "database/semantic_cache.db"
)

cursor = connection.cursor()

cursor.execute("""
    SELECT
        COUNT(*),
        SUM(CASE WHEN status = 'HIT' THEN 1 ELSE 0 END),
        SUM(CASE WHEN status = 'MISS' THEN 1 ELSE 0 END),
        AVG(latency_ms)
    FROM request_logs
""")

total, hits, misses, avg_latency = cursor.fetchone()

total = total or 0
hits = hits or 0
misses = misses or 0
avg_latency = avg_latency or 0

hit_rate = (hits / total * 100) if total > 0 else 0

print("\n========== ShopEase Metrics ==========")

print("Total Requests:", total)
print("Cache Hits:", hits)
print("Cache Misses:", misses)
print("Hit Rate:", round(hit_rate, 2), "%")
print("Average Latency:", round(avg_latency, 2), "ms")
print("LLM Calls:", misses)
print("LLM Calls Saved:", hits)

print("======================================")

connection.close()
