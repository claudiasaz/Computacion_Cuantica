import qutip as qt

I = qt.qeye(2)
ket0 = qt.basis(2, 0)

# CODIFICACIÓN DE SHOR

def agregar_codificacion_shor(circuito):

    # Primera etapa
    circuito.add_gate("CNOT", controls=0, targets=3)
    circuito.add_gate("CNOT", controls=0, targets=6)

    # Segunda etapa
    for q in [0, 3, 6]:

        circuito.add_gate("SNOT", targets=q)

    # Tercera etapa
    for q in [0, 3, 6]:

        circuito.add_gate("CNOT", controls=q, targets=q+1)
        circuito.add_gate("CNOT", controls=q, targets=q+2)



# INTRODUCCIÓN DE ERRORES

def introducir_error(estado, posicion, operador):

    if posicion is None:
        return estado

    operadores = [I] * len(estado.dims[0])

    operadores[posicion] = operador

    E = qt.tensor(operadores)

    return E * estado

# DETECCIÓN DE ERRORES DE INVERSIÓN

def agregar_deteccion(circuito, datos, auxiliares):

    q0, q1, q2 = datos
    a1, a2 = auxiliares

    circuito.add_gate("CNOT", controls=q1, targets=a1)
    circuito.add_gate("CNOT", controls=q0, targets=a1)

    circuito.add_gate("CNOT", controls=q1, targets=a2)
    circuito.add_gate("CNOT", controls=q2, targets=a2)


# CORRECCIÓN DE ERRORES DE INVERSIÓN

def agregar_correccion(circuito, datos, auxiliares):

    q0, q1, q2 = datos
    a1, a2 = auxiliares

    # Corrección del segundo qubit
    circuito.add_gate("TOFFOLI", controls=[a1, a2], targets=q1)

    # Corrección del tercer qubit
    circuito.add_gate("X", targets=a1)

    circuito.add_gate("TOFFOLI", controls=[a1, a2], targets=q2)

    # Corrección del primer qubit
    circuito.add_gate("X", targets=a1)
    circuito.add_gate("X", targets=a2)

    circuito.add_gate("TOFFOLI", controls=[a1, a2], targets=q0)



# DETECCIÓN DE ERRORES DE FASE

def agregar_deteccion_fase(circuito, auxiliares):

    a3, a4 = auxiliares

    # Primer observable: bloques 1 y 2
    circuito.add_gate("SNOT", targets=a3)

    for q in range(0, 6):

        circuito.add_gate("CNOT", controls=a3, targets=q)

    circuito.add_gate("SNOT", targets=a3)

    # Segundo observable: bloques 2 y 3
    circuito.add_gate("SNOT", targets=a4)

    for q in range(3, 9):

        circuito.add_gate("CNOT", controls=a4, targets=q)

    circuito.add_gate("SNOT", targets=a4)

# PUERTA Z DOBLEMENTE CONTROLADA

def agregar_CCZ(circuito, controles, objetivo):

    circuito.add_gate("SNOT", targets=objetivo)

    circuito.add_gate("TOFFOLI", controls=controles,
                      targets=objetivo)

    circuito.add_gate("SNOT", targets=objetivo)


# CORRECCIÓN DE ERRORES DE FASE

def agregar_correccion_fase(circuito, auxiliares):

    a3, a4 = auxiliares

    # Corrección del segundo bloque
    agregar_CCZ(circuito, [a3, a4], 3)

    # Corrección del tercer bloque
    circuito.add_gate("X", targets=a3)

    agregar_CCZ(circuito, [a3, a4], 6)

    # Corrección del primer bloque
    circuito.add_gate("X", targets=a3)
    circuito.add_gate("X", targets=a4)

    agregar_CCZ(circuito, [a3, a4], 0)

# DECODIFICACIÓN DE SHOR

def agregar_decodificacion_shor(circuito):

    # Deshacemos la tercera etapa
    for q in [6, 3, 0]:

        circuito.add_gate("CNOT", controls=q, targets=q+2)
        circuito.add_gate("CNOT", controls=q, targets=q+1)

    # Deshacemos la segunda etapa
    for q in [6, 3, 0]:

        circuito.add_gate("SNOT", targets=q)

    # Deshacemos la primera etapa
    circuito.add_gate("CNOT", controls=0, targets=6)
    circuito.add_gate("CNOT", controls=0, targets=3)

# REINICIALIZACIÓN DE LOS QUBITS AUXILIARES

def reinicializar_auxiliares(estado):

    # Conservamos los nueve qubits de datos
    rho_datos = estado.ptrace(list(range(9)))

    # Matriz densidad de los auxiliares en |00>
    rho_auxiliares = qt.ket2dm(qt.tensor(ket0, ket0))

    # Reconstruimos el sistema de once qubits
    return qt.tensor(rho_datos, rho_auxiliares)


























































