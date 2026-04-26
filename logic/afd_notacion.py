class AFDNotacion:
    def info_formal(self):
        """Retorna la informacion formal del automata (Alfabeto, Estados, Transiciones, etc)"""
        return {
            "tipo": "AFD",
            "alfabeto": ["+", "-", "0-9", ".", "e", "E"],
            "estados": ["q0", "q1", "q2", "q3", "q4", "q5", "q6", "q7", "q_error"],
            "inicial": "q0",
            "finales": ["q2", "q4", "q7"],
            "transiciones": [
                {"origen": "q0", "simbolo": "+, -", "destino": "q1"},
                {"origen": "q0", "simbolo": "0-9", "destino": "q2"},
                {"origen": "q0", "simbolo": ".", "destino": "q3"},
                {"origen": "q1", "simbolo": "0-9", "destino": "q2"},
                {"origen": "q1", "simbolo": ".", "destino": "q3"},
                {"origen": "q2", "simbolo": "0-9", "destino": "q2"},
                {"origen": "q2", "simbolo": ".", "destino": "q4"},
                {"origen": "q2", "simbolo": "e, E", "destino": "q5"},
                {"origen": "q3", "simbolo": "0-9", "destino": "q4"},
                {"origen": "q4", "simbolo": "0-9", "destino": "q4"},
                {"origen": "q4", "simbolo": "e, E", "destino": "q5"},
                {"origen": "q5", "simbolo": "+, -", "destino": "q6"},
                {"origen": "q5", "simbolo": "0-9", "destino": "q7"},
                {"origen": "q6", "simbolo": "0-9", "destino": "q7"},
                {"origen": "q7", "simbolo": "0-9", "destino": "q7"}
            ],
            "imagen_url": "/static/images/afd_notacion.png"
        }

    def validar(self, secuencia):
        """Valida una secuencia paso a paso y retorna el resultado y la lista de estados visitados"""
        cadena = "".join(secuencia)
        estado = 0
        pasos = [{"estado": "q0", "simbolo": "Inicio"}]
        
        for c in cadena:
            if estado == 0:
                if c in ['+', '-']: estado = 1
                elif c.isdigit(): estado = 2
                elif c == '.': estado = 3
                else: estado = -1
            elif estado == 1:
                if c.isdigit(): estado = 2
                elif c == '.': estado = 3
                else: estado = -1
            elif estado == 2:
                if c.isdigit(): estado = 2
                elif c == '.': estado = 4
                elif c.lower() == 'e': estado = 5
                else: estado = -1
            elif estado == 3:
                if c.isdigit(): estado = 4
                else: estado = -1
            elif estado == 4:
                if c.isdigit(): estado = 4
                elif c.lower() == 'e': estado = 5
                else: estado = -1
            elif estado == 5:
                if c in ['+', '-']: estado = 6
                elif c.isdigit(): estado = 7
                else: estado = -1
            elif estado == 6:
                if c.isdigit(): estado = 7
                else: estado = -1
            elif estado == 7:
                if c.isdigit(): estado = 7
                else: estado = -1
            else:
                estado = -1
                
            if estado == -1:
                pasos.append({"estado": "q_error", "simbolo": c})
                return {"resultado": "rechazado", "pasos": pasos}
            
            pasos.append({"estado": f"q{estado}", "simbolo": c})
            
        if estado in [2, 4, 7]:
            return {"resultado": "aceptado", "pasos": pasos}
        return {"resultado": "rechazado", "pasos": pasos}
