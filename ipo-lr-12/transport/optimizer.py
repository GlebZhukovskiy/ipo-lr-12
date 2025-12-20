
class Optimizer:
    def __init__(self, clients, vehicles):
        self.clients = clients
        self.vehicles = vehicles

    def distribute(self):
        result = []
        for client in self.clients:
            for vehicle in self.vehicles:
                if vehicle.load + client.cargo_weight <= vehicle.capacity:
                    vehicle.load += client.cargo_weight
                    result.append((client.name, vehicle.vehicle_id))
                    break
        return result
