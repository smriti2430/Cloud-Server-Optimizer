import pandas as pd
import numpy as np

def generate_heavy_traffic(n_requests=20000):
    np.random.seed(42)
    # Distribute requests over 24 hours (86,400 seconds)
    # Using a mixture of Gaussians to create "Morning" and "Evening" peaks
    peak1 = np.random.normal(loc=36000, scale=3600, size=int(n_requests/2)) # 10 AM peak
    peak2 = np.random.normal(loc=64800, scale=3600, size=int(n_requests/2)) # 6 PM peak
    arrival_times = np.sort(np.concatenate([peak1, peak2]))
    
    # Clip to keep within 24 hours
    arrival_times = np.clip(arrival_times, 0, 86400)
    service_times = np.random.exponential(0.2, n_requests)
    
    df = pd.DataFrame({
        'request_id': range(len(arrival_times)),
        'arrival_time': arrival_times,
        'service_time_required': service_times
    })
    df.to_csv('traffic_data.csv', index=False)
    print(f"✅ Generated {len(df)} requests with 10AM and 6PM peaks.")

if __name__ == "__main__":
    generate_heavy_traffic()