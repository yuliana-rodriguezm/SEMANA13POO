from modelos.vehiculo import Vehiculo

"""Contiene la lógica de negocio para gestionar los vehículos en el garaje."""
class GarajeServicio:
    def __init__(self):
        self._vehiculos = []

    def agregar_vehiculo(self, placa: str, marca: str, propietario: str):
        placa = placa.strip()
        marca = marca.strip()
        propietario = propietario.strip()

        if not placa or not marca or not propietario:
            return False, "Todos los campos son obligatorios."

        if any(v.placa == placa.upper() for v in self._vehiculos):
            return False, f"Ya existe un vehículo con la placa {placa.upper()}."

        vehiculo = Vehiculo(placa, marca, propietario)
        self._vehiculos.append(vehiculo)
        return True, "Vehículo registrado correctamente."

    def listar_vehiculos(self):
        return list(self._vehiculos)

    def total_vehiculos(self):
        return len(self._vehiculos)