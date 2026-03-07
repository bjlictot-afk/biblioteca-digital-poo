# 📚 Sistema de Biblioteca Digital (POO)

Este proyecto implementa un sistema básico de gestión de biblioteca desarrollado en **Python** utilizando **Programación Orientada a Objetos (POO)**.

El sistema permite administrar libros y usuarios, así como realizar préstamos y devoluciones de libros mediante un menú interactivo en consola.

---

## 🎯 Objetivo

Desarrollar una aplicación que permita gestionar una biblioteca digital aplicando conceptos de **Programación Orientada a Objetos**, como:

- Clases
- Objetos
- Encapsulamiento
- Listas
- Métodos
- Modularización del código

---

## 📂 Estructura del Proyecto
biblioteca-digital-poo
│
├── main.py
│
├── biblioteca_app
│
├── modelos
│ ├── libro.py
│ └── usuario.py
│
└── servicios
└── biblioteca_servicios.py


---

## ⚙️ Funcionalidades del Sistema

El sistema permite realizar las siguientes operaciones:

1. Añadir libro
2. Quitar libro
3. Registrar usuario
4. Dar de baja usuario
5. Prestar libro
6. Devolver libro
7. Buscar libro por título
8. Buscar libro por autor
9. Buscar libro por categoría
10. Listar libros prestados por usuario

---

## 🧩 Clases Implementadas

### 📖 Libro
Representa un libro dentro del sistema de biblioteca.

Atributos principales:
- título
- autor
- categoría
- ISBN

---

### 👤 Usuario
Representa un usuario registrado en la biblioteca.

Atributos principales:
- nombre
- ID de usuario
- lista de libros prestados

---

### 🏛 BibliotecaServicio
Clase encargada de gestionar las operaciones principales del sistema:

- gestión de libros
- gestión de usuarios
- préstamos
- devoluciones
- búsquedas

---

## ▶️ Ejecución del Programa

Para ejecutar el sistema:

```bash
python main.py