from PyQt6.QtWidgets import QApplication, QMainWindow, QDialog, QMessageBox,QTableWidgetItem
from PyQt6 import uic
import csv
import os

class Transporte:
    def __init__(self, radioButton_destino, radioButton_horario, lista_asientos,qline_precio_pasajes,asientos_totales,precio_pasaje,ida,vuelta):
        self.radioButton_destino = radioButton_destino
        self.radioButton_horario = radioButton_horario
        self.lista_asientos = lista_asientos
        self.precio_pasajes = qline_precio_pasajes
        self.asientos_destinos=asientos_totales
        self.precio_pasaje = precio_pasaje
        self.ida = ida
        self.vuelta = vuelta
        

    def __str__(self):
        return f"self.radiobutondestino= {self.radioButton_destino.text()}\n self.radiobutonhorario= {self.radioButton_horario.text()}\n self.lista_asientos= {self.lista_asientos}\n self.qline_precios_pasajes= {self.precio_pasajes.text()}\n self.asientos_totales= {len(self.asientos_destinos)}\n self.precio_pasaje= {self.precio_pasaje}"
        

    def actualizar_precio_y_asientos(self):
        if self.radioButton_destino.isChecked() and self.radioButton_horario.isChecked():
            if self.ida.isChecked() or self.vuelta.isChecked():
                precio_total = self.precio_pasaje
                self.precio_pasajes.setText(f"${precio_total}")
                if self.ida.isChecked() and self.vuelta.isChecked():
                    precio_total *= 2
                    


                for i, estado_asiento in enumerate(self.lista_asientos):
                    self.asientos_destinos[i].setEnabled(estado_asiento == 'l')
            else:
                precio_total = 0
                self.precio_pasajes.setText(f"${precio_total}")
        else:
            precio_total = 0
            self.precio_pasajes.setText(f"${precio_total}")
      

class Dinero():
    def __init__(self, caja_inicial_cliente , pago_del_cliente,precio_final):
        self.caja_inicial = caja_inicial_cliente
        self.pago_cliente= pago_del_cliente
        self.precio_pasaje_final = precio_final
        
    def dinero_de_caja(self):
        inicial = 0
        inicial += self.caja_inicial
        total = inicial + self.precio_pasaje_final
        return total

    def vuelto(self):
        vuelto_cliente = self.pago_cliente - self.precio_pasaje_final
        return vuelto_cliente

class Vuelto_final(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi(os.path.join(os.path.dirname(__file__), "sources/turned_f.ui"), self)
        
        

class Tabla(QDialog):
    def __init__(self,tabla):
        super().__init__()
        uic.loadUi(os.path.join(os.path.dirname(__file__), "sources/tabla.ui"), self)
        self.lista = tabla
        self.guardar.clicked.connect(self.guarda)

    def guarda(self):
        archivo = open('sources/datos.csv', 'w', newline='')
        escritor_csv = csv.writer(archivo, delimiter=',', quotechar='"')
        for fila in range(self.tabla.rowCount()):
            datos_fila = []
            for col in range(self.tabla.columnCount()):
                dato = self.tabla.item(fila, col).text()
                datos_fila.append(dato)
            print(f"guardado {datos_fila}")
            escritor_csv.writerow(datos_fila)
        archivo.close()

    def cargar_datos(self):           
        for i in range(len(self.lista)):
            if self.lista[i] != "l":
                filas = self.tabla.rowCount()
                # Insertar fila en tabla
                self.tabla.insertRow(filas)
            
                self.tabla.setItem(filas, 0, QTableWidgetItem(self.lista[i][0]))

                self.tabla.setItem(filas, 1, QTableWidgetItem(self.lista[i][1]))

                self.tabla.setItem(filas, 2, QTableWidgetItem(self.lista[i][2]))

                self.tabla.setItem(filas, 3, QTableWidgetItem(self.lista[i][3]))

                self.tabla.setItem(filas, 4, QTableWidgetItem(self.lista[i][4]))

                self.tabla.setItem(filas, 5, QTableWidgetItem(self.lista[i][5]))

                self.tabla.setItem(filas, 6, QTableWidgetItem(self.lista[i][6]))

    
    def eliminar_datos(self,seleccionados):
        mensaje = QMessageBox()
            # Quitar fila
        for i in range(len(seleccionados)):
            if seleccionados[i] == 1 :
                    self.lista[i]='l'
                    self.tabla.removeRow(i)

        print(self.lista)

class Ventana_eliminar(QDialog):
    def __init__(self, asiento):
        super().__init__()
        uic.loadUi(os.path.join(os.path.dirname(__file__), "sources/ventana_eliminar.ui"), self)
        
        self.checkboxes = [self.disponibilidad_0,self.disponibilidad_1, self.disponibilidad_2,self.disponibilidad_3, self.disponibilidad_4,self.disponibilidad_5,self.disponibilidad_6,self.disponibilidad_7,self.disponibilidad_8,self.disponibilidad_9]
        self.asiento=asiento
    def desmarcar(self):
        for i in range(len(self.checkboxes)):
            checkbox = self.checkboxes[i]
            estado = self.asiento[i]
            checkbox.setEnabled(estado != 'l')  # Invertir el estado

    def obtener_asientos_seleccionados(self):
        return [1 if checkbox.isChecked() else 0 for checkbox in self.checkboxes]

class Caja_inicial(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi(os.path.join(os.path.dirname(__file__), "sources/ventana_caja_inicial.ui"), self)
        self.rejected.connect(self.reject)
        
        
class Dialogo_vuelto(QDialog):
    def __init__(self):
        super().__init__()
        uic.loadUi(os.path.join(os.path.dirname(__file__), "sources/window_turned.ui"), self)
        self.rejected.connect(QMainWindow)
        
        
        

class MiVentana(QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi(os.path.join(os.path.dirname(__file__), "sources/pasoapaso.ui"), self)
        #botones y conectividades:
        self.boton_reserva.clicked.connect(self.reserva)
        self.button.clicked.connect(self.mostrar_asientos)
        self.button_deleted.clicked.connect(self.ventana_eliminar)
        self.button_ver.clicked.connect(self.ver) 
        self.asientos_totales = [self.disponibilidad_0,self.disponibilidad_1, self.disponibilidad_2,self.disponibilidad_3, self.disponibilidad_4,self.disponibilidad_5,self.disponibilidad_6,self.disponibilidad_7,self.disponibilidad_8,self.disponibilidad_9]
        ventana_caja = Caja_inicial()
        f = 1
        while f == 1:
            ventana_caja.exec()
            self.caja_inicial = ventana_caja.lineDinero.text()
            if self.caja_inicial.isdigit() :
                self.box_cash.setText(f"Caja: ${str(self.caja_inicial)}")
                f = 0
            else:
                QMessageBox.critical(self, "Error", "El valor ingresado en la caja inicial no es valido.")
                ventana_caja.lineDinero.setText("")
                f = 1   
        for i in range(10):
            self.asientos_totales[i].setEnabled(False)
            self.button_ver.setEnabled(False)
            self.button_deleted.setEnabled(False)
            self.boton_reserva.setEnabled(False)
            self.ida.setChecked(True)

        
    #listas a usar:
        self.asientos_mendoza_12_15 = ['l'] * 10
        self.asientos_larioja_12_15 = ['l']* 10
        self.asientos_cordoba_12_15 = ['l']* 10
        self.asientos_mendoza_15_30 = ['l'] * 10
        self.asientos_larioja_15_30 = ['l']* 10
        self.asientos_cordoba_15_30 = ['l']* 10
        self.dinero_acumulado=0
    def descuentos(self,obj):
        if obj.radioButton_destino.isChecked() and obj.radioButton_horario.isChecked():
            if self.descuento.currentIndex() == 0 :
                obj.precio_pasaje=obj.precio_pasaje
            elif self.descuento.currentIndex() == 1:
                obj.precio_pasaje =obj.precio_pasaje - 500
                print(f"descuento aplicado precio pasaje {obj.precio_pasaje}")
                #ACA ES EL TEMA DE LOS ASIENTOS      
                
            if self.ida.isChecked() and self.vuelta.isChecked():
                obj.precio_pasaje *= 2
                    
    def mostrar_asientos(self):
        destinos = [self.destino_mendoza, self.destino_cordoba, self.destino_larioja]
        horarios = [self.radioButton_2, self.radioButton_3] 
        precios = [2000,3000,4000]
        
        
        for destino in destinos:
            if self.destino_mendoza.isChecked():
                destino=self.destino_mendoza
            elif self.destino_cordoba.isChecked():
                destino=self.destino_cordoba
            elif self.destino_larioja.isChecked():
                destino=self.destino_larioja
            for horario in horarios:
                if self.radioButton_2.isChecked():
                    horario=self.radioButton_2
                elif self.radioButton_3.isChecked():
                    horario=self.radioButton_3
                for precio in precios:
                    if self.destino_mendoza.isChecked() and self.radioButton_2.isChecked():
                        precio=precios[0]
                        self.transporte = Transporte(destino,horario,self.asientos_mendoza_12_15,self.precio_pasajes,self.asientos_totales,precio,self.ida, self.vuelta)
                    elif self.destino_mendoza.isChecked() and self.radioButton_3.isChecked():
                        precio=precios[0]
                        self.transporte = Transporte(destino,horario,self.asientos_mendoza_15_30,self.precio_pasajes,self.asientos_totales,precio,self.ida, self.vuelta)
                    elif self.destino_larioja.isChecked() and self.radioButton_2.isChecked(): 
                        precio=precios[1]
                        self.transporte = Transporte(destino,horario,self.asientos_larioja_12_15,self.precio_pasajes,self.asientos_totales,precio,self.ida, self.vuelta)
                    elif self.destino_larioja.isChecked() and  self.radioButton_3.isChecked():
                        precio=precios[1]
                        self.transporte = Transporte(destino,horario,self.asientos_larioja_15_30,self.precio_pasajes,self.asientos_totales,precio,self.ida, self.vuelta)
                    elif self.destino_cordoba.isChecked() and self.radioButton_2.isChecked(): 
                        precio=precios[2]
                        self.transporte = Transporte(destino,horario,self.asientos_cordoba_12_15,self.precio_pasajes,self.asientos_totales,precio,self.ida, self.vuelta)
                    elif self.destino_cordoba.isChecked()and self.radioButton_3.isChecked():
                        precio=precios[2]
                        self.transporte = Transporte(destino,horario,self.asientos_cordoba_15_30,self.precio_pasajes,self.asientos_totales,precio,self.ida, self.vuelta)
                    
        if  self.destino_mendoza.isChecked() or self.destino_cordoba.isChecked()  or self.destino_larioja.isChecked() :
            if self.radioButton_2.isChecked()  or self.radioButton_3.isChecked() :
                if self.ida.isChecked()  or self.vuelta.isChecked() :
                    
                    
                    self.descuentos(self.transporte)
                    self.transporte.actualizar_precio_y_asientos()
                    self.cantidad_asientos(self.transporte)
                    self.crear_ventana_tabla(self.transporte)
        else:
            QMessageBox.critical(self, "Error", "Necesita especificar destino,horario,ida o vuelta.")
        

    #RESERVA DE ASIENTOS
    def bucle_verificacion(self,obj):
        
        x=0
        
        while x < len(obj.lista_asientos):
            if self.asientos_totales[x].isChecked():
                obj.lista_asientos[x] = 'o'
                self.asientos_totales[x].setEnabled(False)
                self.asientos_totales[x].setChecked(False)
                print(f"asiento ocupado {obj.lista_asientos}")
                self.button_deleted.setEnabled(True)
            x = x + 1

    def cargar_pasajero(self,obj,asiento):
        if obj.radioButton_destino.isChecked and obj.radioButton_horario.isChecked:
            for j in range(len(asiento)):
                    if asiento[j]=='o':
                        if self.ida.isChecked():
                            asiento[j]=f"{self.input_nombre.text()}, {self.input_apellido.text()}, {self.dni}, {obj.radioButton_destino.text()}, {obj.radioButton_horario.text()}, {j+1}, {self.ida.text()}"
                        if self.ida.isChecked() and self.vuelta.isChecked():
                            asiento[j]=f"{self.input_nombre.text()}, {self.input_apellido.text()}, {self.dni}, {obj.radioButton_destino.text()}, {obj.radioButton_horario.text()}, {j+1}, Ida y Vuelta"    
                        asiento[j]=asiento[j].split(", ")
        QMessageBox.information(self, "Información", "Reserva exitosa")
        print(f"cargada {asiento}")


    def crear_window(self, obj):
            window = Dialogo_vuelto()
            if self.ida.isChecked() and self.vuelta.isChecked():
                obj.precio_pasaje
            f = 1
            while f == 1:
                if (window.exec()):
                    if window.line_pago.text().isdigit() and window.line_pago.text() != "":
                        pago_cliente = int(window.line_pago.text())   
                        if pago_cliente >= obj.precio_pasaje:
                            self.dinero = Dinero(int(self.caja_inicial), pago_cliente, obj.precio_pasaje)
                            self.Vuelto = self.dinero.vuelto()
                            window_turned = Vuelto_final()
                            window_turned.vuelto_cliente_f.setText(f'$ {str(self.Vuelto)}')

                            if window_turned.exec():
                                window_turned.show()
                                dinero_general = self.dinero.dinero_de_caja()
                                self.dinero_acumulado += dinero_general
                            self.box_cash.setText(f"Caja: ${str(self.dinero_acumulado)}")
                            self.dinero_acumulado -= int(self.caja_inicial)
                            f = 0
                        else:
                            QMessageBox.warning(self, "Advertencia", "El monto ingresado es menor al precio del pasaje. Ingrese monto correcto")
                            window.line_pago.setText("")
                    else:
                        QMessageBox.warning(self, "Advertencia", "No ingresó un valor válido")
                        window.line_pago.setText("")

    def reserva(self):
        if not any(vuelta.isChecked() for vuelta in self.asientos_totales):
            QMessageBox.warning(self, "Advertencia", "Por favor, marque al menos un asiento antes de reservar.")
            return
        if self.input_dni.text().isdigit() and self.input_nombre.text().isalpha() and self.input_apellido.text().isalpha() and self.input_nombre.text() != "" and self.input_apellido.text() != "":
            self.dni=self.input_dni.text()

            self.bucle_verificacion(self.transporte)
            self.crear_window(self.transporte)
            self.cargar_pasajero(self.transporte,self.transporte.lista_asientos)
            self.input_dni.setText("")
            self.input_apellido.setText("")
            self.input_nombre.setText("")

        else:

            QMessageBox.critical(self, "Error", "El valor ingresado en el campo Dni es invalido o no ingreso los datos del pasajero.")
            self.input_dni.setText("")
            self.input_apellido.setText("")
            self.input_nombre.setText("")
        self.cantidad_asientos(self.transporte)
        self.crear_ventana_tabla(self.transporte)


    def actualizar_a_libre(self,obj):
        for i in range(len(self.asientos_seleccionados)):
                if self.asientos_seleccionados[i]:
                    obj.lista_asientos[i] = 'l'  # Invertir el estado
                    self.asientos_totales[i].setEnabled(True) # Habilitar el botón
    
    def crear_ventana_eliminar(self,obj,asientos):
        
        dialogo = Ventana_eliminar(asientos)
        dialogo.desmarcar()
        if dialogo.exec():
            self.asientos_seleccionados = dialogo.obtener_asientos_seleccionados()
            print(f"selecionados {self.asientos_seleccionados}")
            for i in range(len(self.asientos_seleccionados)):
                if self.asientos_seleccionados[i] == 1:
                    QMessageBox.information(self, "Información", f"Se elimino el pasaje de {self.transporte.lista_asientos[i][0]},{self.transporte.lista_asientos[i][1]}.")
                    self.ventana_tabla.eliminar_datos(self.asientos_seleccionados)
                    self.actualizar_a_libre(obj) # Habilitar el botón
                    
        return dialogo
        
    def restar(self,obj):
                for i in range(len(self.asientos_seleccionados)):
                    if self.asientos_seleccionados[i] == 1:
                        self.dinero_acumulado-=(obj.precio_pasaje) 
                        self.box_cash.setText(f"Caja: ${str(self.dinero_acumulado)}")
                        encaja=self.dinero_acumulado+int(self.caja_inicial)
                        self.box_cash.setText(f"Caja: ${str(encaja)}")
                        self.asientos_seleccionados[i]=0

    def ventana_eliminar(self):
        # Crear una instancia de MiDialogo con la lista invertida
        self.crear_ventana_eliminar(self.transporte,self.transporte.lista_asientos)
        self.restar(self.transporte)
        self.crear_ventana_tabla(self.transporte)


    def cantidad_asientos(self,obj):
            cantidad_asientos = obj.lista_asientos.count("l")
            self.asientoslibres.setText(str(cantidad_asientos))
            self.button_ver.setEnabled(True)
            self.boton_reserva.setEnabled(True)

            print(f"en {obj.radioButton_destino.text()},horario {obj.radioButton_horario.text()} cantidad de asientos{cantidad_asientos}")

    def crear_ventana_tabla(self, obj):# Muestra la ventana de la tabla
            self.ventana_tabla = Tabla(obj.lista_asientos)
            print(f"en tabla {obj.radioButton_destino.text()} ,{obj.radioButton_horario.text()}")
            self.ventana_tabla.cargar_datos()
            return self.ventana_tabla

    def ver(self):

        self.ventana_tabla.exec()

app= QApplication([])
mi_ventana = MiVentana()
mi_ventana.show()
app.exec()
