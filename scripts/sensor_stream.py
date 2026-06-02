# Smart Traffic Control System - IoT Sensor Telemetry Pipeline
import random
import time

def simulate_hardware_telemetry():
    # Hardware inventory defined in project requirements (Slide 12)
    hardware_inventory = [
        {"id": "VIP_CAM_KADIKOY", "tech": "Image Processing Video Feed (VIPs)"},
        {"id": "INDUCTIVE_LOOP_E5", "tech": "Road-Embedded Magnetic Sensor"},
        {"id": "RADAR_MECIDIYEKOY", "tech": "Microwave Speed Sensor"},
        {"id": "LIDAR_USKUDAR", "tech": "3D Laser Geometric Scanner"}
    ]
    
    print("[LOG] Ingesting real-time telemetry packets via Apache Kafka pipelines...")
    
    # Select a random sensor node to stream data
    active_node = random.choice(hardware_inventory)
    sample_metrics = random.randint(15, 85)
    
    print(f"\n[STREAM INGEST] Node ID: {active_node['id']} | Subsystem: {active_node['tech']}")
    print(f" -> Telemetry captured: {sample_metrics} vehicles/minute vector flow.")
    print(" -> Connection Protocol: Transmitting data over C-V2X Secure Infrastructure.")

if __name__ == "__main__":
    simulate_hardware_telemetry()
