class AFDTransacciones:
    def info_formal(self):
        """Retorna la informacion formal del automata (Alfabeto, Estados, Transiciones, etc)"""
        return {
            "tipo": "AFD",
            "alfabeto": ["a", "c", "l", "e"],
            "estados": ["q0", "q1", "q2", "q3", "q4"],
            "inicial": "q0",
            "finales": ["q3"],
            "transiciones": [
                {"origen": "q0", "simbolo": "a", "destino": "q1"},
                {"origen": "q0", "simbolo": "e", "destino": "q4"},
                {"origen": "q1", "simbolo": "c", "destino": "q2"},
                {"origen": "q1", "simbolo": "e", "destino": "q4"},
                {"origen": "q2", "simbolo": "l", "destino": "q3"},
                {"origen": "q2", "simbolo": "e", "destino": "q4"}
            ],
            "imagen_url": "/static/images/afd_transacciones.png"
        }

    def validar(self, secuencia):
        """Valida una secuencia paso a paso y retorna el resultado y la lista de estados visitados"""
        estado = "q0"
        pasos = [{"estado": estado, "simbolo": "Inicio"}]
        
        for simbolo in secuencia:
            if estado == "q0":
                if simbolo == "a": estado = "q1"
                elif simbolo == "e": estado = "q4"
                else: estado = "q4"
            elif estado == "q1":
                if simbolo == "c": estado = "q2"
                elif simbolo == "e": estado = "q4"
                else: estado = "q4"
            elif estado == "q2":
                if simbolo == "l": estado = "q3"
                elif simbolo == "e": estado = "q4"
                else: estado = "q4"
            else:
                estado = "q4"
                
            pasos.append({"estado": estado, "simbolo": simbolo})
            
        if estado == "q3":
            return {"resultado": "aceptado", "pasos": pasos}
        return {"resultado": "rechazado", "pasos": pasos}
