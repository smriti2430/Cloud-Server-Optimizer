# Cloud Infrastructure Elasticity Optimizer ☁️⚙️

## 🎯 Project Overview
This project implements a **Stochastic Optimization** model to solve the "Auto-scaling" problem in cloud computing. Using **Queueing Theory (M/M/c models)**, the system determines the minimum number of virtual servers required to handle fluctuating web traffic while strictly adhering to a defined **Service Level Agreement (SLA)**.

## 🧠 Operational Research Framework
The core of this engine is the **Erlang-C formula**, used to calculate the probability of delay and the expected waiting time ($W_q$) in a multi-server system.

### Key Parameters:
- **Arrival Rate ($\lambda$):** Modeled as a Poisson process using synthetic web request data.
- **Service Rate ($\mu$):** Constant processing capacity per server instance.
- **Decision Variable ($c$):** Number of active server instances.
- **Objective Function:** Minimize $c$ subject to $W_q \leq 100ms$.



## 🛠 Features
- **Dynamic Traffic Simulation:** Generates 24-hour traffic profiles with morning and evening peak surges.
- **Optimality Metrics:** Calculates a "Utilization Index" to measure how efficiently resources are being used without breaching the SLA.
- **Automated Scaling Logic:** Incrementally adjusts capacity ($c$) to find the global optimum for every hour of operation.

## 📊 Results & Performance
The model successfully identifies the "Knee of the Curve" in system utilization, ensuring:
1. **SLA Compliance:** 100% of hours met the < 0.1s wait time threshold.
2. **Cost Efficiency:** Resources are scaled down to 1 server during low-traffic periods (03:00 - 05:00).
3. **Optimality:** Achieved high utilization percentages during peak hours (10:00 & 18:00) without system instability.

## 🚀 How to Run
1. Create a virtual environment: `python3 -m venv venv`
2. Activate it: `source venv/bin/activate`
3. Install dependencies: `pip install pandas numpy scipy`
4. Generate Data: `python traffic_gen.py`
5. Run Optimizer: `python balancer_engine.py`