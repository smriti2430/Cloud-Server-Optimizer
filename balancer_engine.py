import pandas as pd
import numpy as np
import math

SERVICE_RATE_MU = 5.0  
SLA_WAIT_THRESHOLD = 0.1 

def calculate_mmc_wait(lam, mu, c):
    rho = lam / (c * mu)
    if rho >= 1: return float('inf') 
    term1 = ((c * rho)**c) / (math.factorial(c) * (1 - rho))
    sum_term = sum([((c * rho)**k) / math.factorial(k) for k in range(c)])
    prob_wait = term1 / (sum_term + term1)
    return (prob_wait * rho) / (lam * (1 - rho))

def optimize_servers():
    print("🚀 Cleaning and Optimizing Cloud Resources...")
    try:
        df = pd.read_csv('traffic_data.csv')
    except:
        print("❌ Run traffic_gen.py first!")
        return

    df['hour'] = (df['arrival_time'] // 3600).astype(int)
    final_results = []

    for hour in range(24):
        hourly_data = df[df['hour'] == hour]
        lam = len(hourly_data) / 3600
        
        if lam == 0:
            final_results.append({
                "Hour": hour, "Arrival_Rate": 0.0, "Servers": 1, 
                "Wait_Time": 0.0, "Optimality": "100%", "SLA_Met": "YES"
            })
            continue

        c = max(1, int(np.ceil(lam / SERVICE_RATE_MU)))
        while True:
            wait_time = calculate_mmc_wait(lam, SERVICE_RATE_MU, c)
            if wait_time <= SLA_WAIT_THRESHOLD: break
            c += 1

        utilization = (lam / (c * SERVICE_RATE_MU)) * 100
        final_results.append({
            "Hour": hour, 
            "Arrival_Rate": round(lam, 2), 
            "Servers": c, 
            "Wait_Time": round(wait_time, 4),
            "Optimality": f"{round(utilization, 2)}%",
            "SLA_Met": "YES" if wait_time <= SLA_WAIT_THRESHOLD else "NO"
        })

    report = pd.DataFrame(final_results)
    print("\n" + "="*65)
    print("             CLOUD SERVER SCALING REPORT")
    print("="*65)
    print(report.to_string(index=False))
    print("="*65)
    report.to_csv('final_scaling_plan.csv', index=False)

if __name__ == "__main__":
    optimize_servers()