import sys
import math
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *

class MandalaCanvas(QGraphicsScene):
    def __init__(self):
        super().__init__()
        self.setSceneRect(0, 0, 600, 600)

    def deleteSelected(self):
        for item in self.selectedItems():
            self.removeItem(item)

class MandalaApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mnadalas Interactivas")
        self.setGeometry(100, 100, 850, 700)
        self.color = QColor('blue')
        self.init_ui()
    
    def init_ui(self):
        main_layout = QHBoxLayout()

        self.scene = MandalaCanvas()
        self.view = QGraphicsView(self.scene)
        self.view.setStyleSheet("background-color: white;")
        self.view.setDragMode(QGraphicsView.RubberBandDrag)
        main_layout.addWidget(self.view, stretch=3)

        control_panel = QVBoxLayout()

        shape_group = QGroupBox("Figura")
        shape_layout = QVBoxLayout()
        self.shape_combo = QComboBox()
        self.shape_combo.addItems(["Círculo", "Estrella", "Pétalo"])
        shape_layout.addWidget(QLabel("Tipo:"))
        shape_layout.addWidget(self.shape_combo)
        shape_group.setLayout(shape_layout)
        control_panel.addWidget(shape_group)

        param_group = QGroupBox("Parámetros")
        param_layout= QVBoxLayout()
        self.rep_spin = QSpinBox()
        self.rep_spin.setRange(4, 100)
        self.rep_spin.setValue(12)
        self.size_spin = QSpinBox()
        self.size_spin.setRange(10, 200)
        self.size_spin.setValue(60)
        param_layout.addWidget(QLabel("Repeticiones:"))
        param_layout.addWidget(self.rep_spin)
        param_layout.addWidget(QLabel("¨Tamaño:"))
        param_layout.addWidget(self.size_spin)
        param_group.setLayout(param_layout)
        control_panel.addWidget(param_group)

        color_group = QGroupBox("Color del contorno")
        color_layout = QVBoxLayout()
        color_btn = QPushButton("Seleccionar color")
        color_btn.clicked.connect(self.choose_color)
        color_layout.addWidget(color_btn)
        color_group.setLayout(color_layout)
        control_panel.addWidget(color_group)

        action_group = QGroupBox('Acciones')
        action_layout = QVBoxLayout()
        draw_btn = QPushButton("🖌️ Dibujar figura")  # Botón para dibujar
        draw_btn.clicked.connect(self.draw_mandala)
        delete_btn = QPushButton("🗑️ Borrar figuras seleccionadas")  # Botón para borrar
        delete_btn.clicked.connect(self.scene.deleteSelected)
        action_layout.addWidget(draw_btn)
        action_layout.addWidget(delete_btn)
        action_group.setLayout(action_layout)
        control_panel.addWidget(action_group)

        # Añade el panel de controles al layout principal
        main_layout.addLayout(control_panel, stretch=1)
        self.setLayout(main_layout)

    def choose_color(self):
        # Abre un diálogo para seleccionar color
        color = QColorDialog.getColor()
        if color.isValid():
            self.color = color  # Guarda el color seleccionado

    def draw_mandala(self):
        # Dibuja una figura repetida en forma de mandala
        reps = self.rep_spin.value()  # Número de repeticiones
        size = self.size_spin.value()  # Tamaño de cada figura
        shape = self.shape_combo.currentText()  # Tipo de figura seleccionada
        center = QPointF(300, 300)  # Centro del mandala

        for i in range(reps):
            angle = 360 / reps * i  # Ángulo de rotación para cada figura
            rad = math.radians(angle)
            dx = math.cos(rad) * 100  # Desplazamiento en X
            dy = math.sin(rad) * 100  # Desplazamiento en Y
            pos = QPointF(center.x() + dx, center.y() + dy)  # Posición final

            # Crea la figura según el tipo seleccionado
            if shape == "Círculo":
                item = QGraphicsEllipseItem(-size/2, -size/2, size, size)
            elif shape == "Estrella":
                item = self.create_star(size)
            elif shape == "Pétalo":
                item = self.create_petals(size)

            # Estilo sin relleno y con contorno
            item.setBrush(QBrush(Qt.NoBrush))  # Sin relleno
            item.setPen(QPen(self.color, 2))   # Contorno con color y grosor
            item.setFlags(item.ItemIsMovable | item.ItemIsSelectable)  # Movible y seleccionable
            item.setPos(pos)  # Posición en el lienzo
            self.scene.addItem(item)  # Añade la figura al lienzo

    def create_star(self, size):
        # Crea una estrella de 5 puntas
        points = []
        for i in range(10):
            angle = i * 36
            radius = size if i % 2 == 0 else size / 2  # Alterna entre punta y base
            rad = math.radians(angle)
            x = math.cos(rad) * radius
            y = math.sin(rad) * radius
            points.append(QPointF(x, y))
        return QGraphicsPolygonItem(QPolygonF(points))  # Devuelve la figura

    def create_petals(self, size):
        # Crea una figura con forma de pétalo doble
        points = []
        for i in range(2):
            angle = i * 180
            rad = math.radians(angle)
            x = math.cos(rad) * size
            y = math.sin(rad) * size
            points.append(QPointF(x, y))
        return QGraphicsPolygonItem(QPolygonF(points))  # Devuelve la figura

# Punto de entrada de la aplicación
if __name__ == "__main__":
    app = QApplication(sys.argv)  # Crea la aplicación
    window = MandalaApp()  # Instancia de la ventana principal
    window.show()  # Muestra la ventana
    sys.exit(app.exec_())  # Ejecuta el bucle prin

