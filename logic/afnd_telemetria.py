class AFNDTelemetria:
    def info_formal(self):
        """Retorna la informacion formal del automata (Alfabeto, Estados, Transiciones, etc)"""
        return {
            "tipo": "AFND",
            "alfabeto": ["r", "t", "h", "c", "λ"],
            "estados": ["q0", "q1", "q2", "q3", "q4", "q5"],
            "inicial": "q0",
            "finales": ["q3"],
            "transiciones": [
                {"origen": "q0", "simbolo": "r", "destino": "q1"},
                {"origen": "q1", "simbolo": "λ", "destino": "q2, q4"},
                {"origen": "q2", "simbolo": "c", "destino": "q3"},
                {"origen": "q4", "simbolo": "t, h", "destino": "q5"},
                {"origen": "q5", "simbolo": "λ", "destino": "q4"},
                {"origen": "q5", "simbolo": "c", "destino": "q3"}
            ],
            "imagen_url": "/static/images/afnd_telemetria.png"
        }

    def clausura_lambda(self, estados):
        """Calcula la clausura epsilon (lambda) de un conjunto de estados"""
        clausura = set(estados)
        pila = list(estados)
        
        while pila:
            estado = pila.pop()
            siguientes = []
            if estado == "q1":
                siguientes = ["q2", "q4"]
            elif estado == "q5":
                siguientes = ["q4"]
                
            for s in siguientes:
                if s not in clausura:
                    clausura.add(s)
                    pila.append(s)
        return clausura

    def validar(self, secuencia):
        """Valida una secuencia paso a paso usando conjuntos de estados simultaneos (set) y clausura lambda"""
        # El estado inicial real es la clausura lambda de {q0}
        estados_actuales = self.clausura_lambda({"q0"})
        estado_str = ", ".join(sorted(estados_actuales))
        pasos = [{"estado": f"{{{estado_str}}}", "simbolo": "Inicio"}]
        
        if not secuencia:
            return {"resultado": "rechazado", "pasos": pasos}
            
        for simbolo in secuencia:
            estados_siguientes = set()
            for estado in estados_actuales:
                if estado == "q0":
                    if simbolo == "r": estados_siguientes.add("q1")
                elif estado == "q2":
                    if simbolo == "c": estados_siguientes.add("q3")
                elif estado == "q4":
                    if simbolo in ["t", "h"]: estados_siguientes.add("q5")
                elif estado == "q5":
                    if simbolo == "c": estados_siguientes.add("q3")
            
            # Aplicar clausura lambda a los estados siguientes
            estados_siguientes = self.clausura_lambda(estados_siguientes)
            
            if not estados_siguientes:
                pasos.append({"estado": "{}", "simbolo": simbolo})
                return {"resultado": "rechazado", "pasos": pasos}
                
            estado_str = ", ".join(sorted(estados_siguientes))
            pasos.append({"estado": f"{{{estado_str}}}", "simbolo": simbolo})
            estados_actuales = estados_siguientes
            
        if "q3" in estados_actuales:
            return {"resultado": "aceptado", "pasos": pasos}
        return {"resultado": "rechazado", "pasos": pasos}
