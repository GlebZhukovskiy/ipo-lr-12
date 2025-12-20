import dearpygui.dearpygui as dpg
from transport.client import Client
from transport.vehicle import Vehicle
from transport.optimizer import Optimizer

clients = []
vehicles = []

def add_client(sender, app_data):
    try:
        name = dpg.get_value("client_name")
        weight = float(dpg.get_value("client_weight"))
        vip = dpg.get_value("client_vip")
        client = Client(name, weight, vip)
        clients.append(client)
        dpg.set_value("status", f"Клиент {name} добавлен")
    except Exception as e:
        dpg.set_value("status", f"Ошибка: {e}")

def add_vehicle(sender, app_data):
    try:
        type_ = dpg.get_value("vehicle_type")
        capacity = float(dpg.get_value("vehicle_capacity"))
        vehicle = Vehicle(len(vehicles)+1, type_, capacity)
        vehicles.append(vehicle)
        dpg.set_value("status", f"Транспорт {vehicle.vehicle_id} добавлен")
    except Exception as e:
        dpg.set_value("status", f"Ошибка: {e}")

def distribute(sender, app_data):
    optimizer = Optimizer(clients, vehicles)
    result = optimizer.distribute()
    dpg.set_value("status", f"Распределение завершено: {result}")

def export_results(sender, app_data):
    with open("results.txt", "w", encoding="utf-8") as f:
        for v in vehicles:
            f.write(str(v) + "\n")
    dpg.set_value("status", "Результаты сохранены в results.txt")

dpg.create_context()
dpg.create_viewport(title="Распределение грузов", width=600, height=400)

with dpg.window(label="Главное окно"):
    dpg.add_input_text(label="Имя клиента", tag="client_name")
    dpg.add_input_text(label="Вес груза", tag="client_weight")
    dpg.add_checkbox(label="VIP", tag="client_vip")
    dpg.add_button(label="Добавить клиента", callback=add_client)

    dpg.add_combo(["Грузовик", "Поезд"], label="Тип транспорта", tag="vehicle_type")
    dpg.add_input_text(label="Грузоподъемность", tag="vehicle_capacity")
    dpg.add_button(label="Добавить транспорт", callback=add_vehicle)

    dpg.add_button(label="Распределить грузы", callback=distribute)
    dpg.add_button(label="Экспорт результата", callback=export_results)
    dpg.add_text("", tag="status")

dpg.setup_dearpygui()
dpg.show_viewport()
dpg.start_dearpygui()
dpg.destroy_context()
