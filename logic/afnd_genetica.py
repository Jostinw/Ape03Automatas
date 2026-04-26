class AFNDGenetica:
    def info_formal(self):
        """Retorna la informacion formal del automata (Alfabeto, Estados, Transiciones, etc)"""
        return {
            "tipo": "AFND",
            "alfabeto": ["K", "G", "F", "Otros"],
            "estados": ["q0", "q1", "q2", "q3", "q_error"],
            "inicial": "q0",
            "finales": ["q3"],
            "transiciones": [
                {"origen": "q0", "simbolo": "K", "destino": "q1"},
                {"origen": "q1", "simbolo": "G", "destino": "q2"},
                {"origen": "q2", "simbolo": "K, G, Otros", "destino": "q2"},
                {"origen": "q2", "simbolo": "F", "destino": "{q2, q3}"}
            ],
            "imagen_url": "/static/images/afnd_genetica.png"
        }

    def validar(self, secuencia):
        """Valida una secuencia paso a paso usando conjuntos de estados simultaneos (set)"""
        estados_actuales = {"q0"}
        pasos = [{"estado": "{q0}", "simbolo": "Inicio"}]
        
        for simbolo in secuencia:
            estados_siguientes = set()
            for estado in estados_actuales:
                if estado == "q0":
                    if simbolo == "K":
                        estados_siguientes.add("q1")
                elif estado == "q1":
                    if simbolo == "G":
                        estados_siguientes.add("q2")
                elif estado == "q2":
                    # Transicion a si mismo con cualquier simbolo
                    estados_siguientes.add("q2")
                    # Transicion simultanea a q3 si el simbolo es F
                    if simbolo == "F":
                        estados_siguientes.add("q3")
                # q3 no tiene transiciones salientes
                        
            if not estados_siguientes:
                pasos.append({"estado": "{q_error}", "simbolo": simbolo})
                return {"resultado": "rechazado", "pasos": pasos}
                
            estado_str = ", ".join(sorted(estados_siguientes))
            pasos.append({"estado": f"{{{estado_str}}}", "simbolo": simbolo})
            estados_actuales = estados_siguientes
            
        if "q3" in estados_actuales:
            return {"resultado": "aceptado", "pasos": pasos}
        return {"resultado": "rechazado", "pasos": pasos}
