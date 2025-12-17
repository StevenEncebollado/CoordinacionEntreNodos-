# Coordinación entre Nodos: Elección de Líder (Election Algorithms)

## Descripción del Problema
En los sistemas distribuidos, varios nodos trabajan juntos para mantener un servicio funcionando. Para que todo marche bien siempre se necesita un líder que coordine a los demás nodos, este líder es el encargado de organizar, recibir solicitudes y mantener la información sincronizada evitando conflictos. El problema surge cuando el líder falla o se desconecta: si los nodos no pueden elegir rápidamente un nuevo líder, el sistema puede quedar inoperativo o generar inconsistencias.

---

## Configuración del Entorno (Breve)
1. **Requisitos:**
   - Python instalado en el sistema.
2. **Instalación:**
   - No se requieren librerías externas. El código utiliza solo módulos estándar (`random`, `time`).
3. **Ejecución:**
   - Ubique el archivo `nodo.py` en una carpeta.
   - Ejecute en terminal:
   
     python nodo.py
     

## ¿Cómo reproducir el problema?
1. Ejecute el script `nodo.py`.
2. Observe la salida en la terminal:
   - Se muestra el estado inicial de los nodos y el líder elegido.
   - Se simula la caída del líder.
   - Se realiza una elección descoordinada de un nuevo líder.


## ¿Qué se observa?
- Inicialmente, un nodo es elegido correctamente como líder.
- Tras la caída del líder, dos nodos pueden llegar a considerarse líderes al mismo tiempo.
- El estado final muestra más de un nodo con el rol de líder.

---

## Explicación del Error
El error ocurre porque tras la caída del líder los nodos restantes intentan elegir un nuevo líder sin coordinación ni sincronización. Debido a retrasos o falta de comunicación, dos nodos pueden asumir el rol de líder simultáneamente. Esto refleja un problema real en sistemas distribuidos: **la falta de mecanismos de consenso o sincronización puede llevar a la existencia de múltiples líderes, generando conflictos y comportamientos inesperados en el sistema**.

## Autores: 
- Emilia Navarrete 
- Steven Mero