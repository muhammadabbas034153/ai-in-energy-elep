# This calculates how much energy you used!
def calculate_energy_kw_to_kwh(kw, minutes):
    return kw * (minutes / 60.0)

# This finds your biggest electricity use (max demand)
def find_max_demand(load_list):
    return max(load_list)

# Example usage:
if __name__ == "__main__":
    my_loads = [1.2, 2.5, 3.0, 1.8]  # kW every hour
    print("Max Demand:", find_max_demand(my_loads), "kW")
    print("Energy in 15 mins:", calculate_energy_kw_to_kwh(3.0, 15), "kWh")