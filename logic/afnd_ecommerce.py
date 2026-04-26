class AFNDEcommerce:
    def info_formal(self):
        """Retorna la informacion formal del automata (Alfabeto, Estados, Transiciones, etc)"""
        return {
            "tipo": "AFND",
            "alfabeto": ["h", "s", "c"],
            "estados": ["q0", "q1", "q2", "q3", "q4", "q_error"],
            "inicial": "q0",
            "finales": ["q4"],
            "transiciones": [
                {"origen": "q0", "simbolo": "h", "destino": "q1"},
                {"origen": "q1", "simbolo": "s", "destino": "q2"},
                {"origen": "q2", "simbolo": "s", "destino": "{q2, q3}"},
                {"origen": "q3", "simbolo": "c", "destino": "q4"}
            ],
            "imagen_url": "/static/images/afnd_ecommerce.png"
        }

    def validar(self, secuencia):
        """Valida una secuencia paso a paso usando conjuntos de estados simultaneos (set)"""
        estados_actuales = {"q0"}
        pasos = [{"estado": "{q0}", "simbolo": "Inicio"}]
        
        for simbolo in secuencia:
            estados_siguientes = set()
            for estado in estados_actuales:
                if estado == "q0":
                    if simbolo == "h":
                        estados_siguientes.add("q1")
                elif estado == "q1":
                    if simbolo == "s":
                        estados_siguientes.add("q2")
                elif estado == "q2":
                    if simbolo == "s":
                        estados_siguientes.add("q2")
                        estados_siguientes.add("q3")
                elif estado == "q3":
                    if simbolo == "c":
                        estados_siguientes.add("q4")
                # q4 no tiene transiciones salientes
                        
            if not estados_siguientes:
                pasos.append({"estado": "{q_error}", "simbolo": simbolo})
                return {"resultado": "rechazado", "pasos": pasos}
                
            estado_str = ", ".join(sorted(estados_siguientes))
            pasos.append({"estado": f"{{{estado_str}}}", "simbolo": simbolo})
            estados_actuales = estados_siguientes
            
        if "q4" in estados_actuales:
            return {"resultado": "aceptado", "pasos": pasos}
        return {"resultado": "rechazado", "pasos": pasos}
