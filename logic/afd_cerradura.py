class AFDCerradura:
    def info_formal(self):
        """Retorna la informacion formal del automata (Alfabeto, Estados, Transiciones, etc)"""
        return {
            "tipo": "AFD",
            "alfabeto": ["f", "o"],
            "estados": ["q0", "q1", "q2", "q3", "q4"],
            "inicial": "q0",
            "finales": ["q4"],
            "transiciones": [
                {"origen": "q0", "simbolo": "f", "destino": "q1"},
                {"origen": "q0", "simbolo": "o", "destino": "q4"},
                {"origen": "q1", "simbolo": "f", "destino": "q2"},
                {"origen": "q1", "simbolo": "o", "destino": "q4"},
                {"origen": "q2", "simbolo": "f", "destino": "q3"},
                {"origen": "q2", "simbolo": "o", "destino": "q4"},
                {"origen": "q4", "simbolo": "f, o", "destino": "q4"}
            ],
            "imagen_url": "/static/images/afd_cerradura.png"
        }

    def validar(self, secuencia):
        """Valida una secuencia paso a paso y retorna el resultado y la lista de estados visitados"""
        estado = "q0"
        pasos = [{"estado": "q0", "simbolo": "Inicio"}]
        
        for simbolo in secuencia:
            if estado == "q0":
                if simbolo == "f": estado = "q1"
                elif simbolo == "o": estado = "q4"
                else: estado = "q_error"
            elif estado == "q1":
                if simbolo == "f": estado = "q2"
                elif simbolo == "o": estado = "q4"
                else: estado = "q_error"
            elif estado == "q2":
                if simbolo == "f": estado = "q3"
                elif simbolo == "o": estado = "q4"
                else: estado = "q_error"
            elif estado == "q3":
                estado = "q_error"
            elif estado == "q4":
                if simbolo in ["f", "o"]: estado = "q4"
                else: estado = "q_error"
            else:
                estado = "q_error"
                
            pasos.append({"estado": estado, "simbolo": simbolo})
            if estado == "q_error":
                break
                
        if estado == "q4":
            return {"resultado": "aceptado", "pasos": pasos}
        elif estado == "q3":
            return {"resultado": "bloqueado", "pasos": pasos}
        return {"resultado": "rechazado", "pasos": pasos}
