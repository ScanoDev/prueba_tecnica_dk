[
    {
        "name": "consultarPronostico",
        "description": "Consultar pronóstico para un equipo en una fecha específica",
        "inputSchema": {
            "type": "object",
            "properties": {
                "equipo": {
                    "type": "string",
                    "description": "Equipo1 o Equipo2"
                },
                "mes": {
                    "type": "string",
                    "description": "mes con el formayo aaaa-mm"
                }
            },
            "required": [
                "equipo",
                "mes"
            ]
        }
    },
    {
        "name": "consultarHistorico",
        "description": "promedio, máximo o mínimo histórico de un insumo o equipo entre dos fechas",
        "inputSchema": {
            "type": "object",
            "properties": {
                "serie": {
                    "type": "string",
                    "description": "Price_X, Price_Y, Price_Z, Price_Equipo1, Price_Equipo2"
                },
                "fecha_inicio": {
                    "type": "string",
                    "description": "fecha de inicio en formato aaaa-mm-dd"
                },
                "fecha_fin": {
                    "type": "string",
                    "description": "fecha de fin en formato aaaa-mm-dd"
                },
                "metrica": {
                    "type": "string",
                    "description": "la métrica a calcular (promedio, maximo, minimo)"
                }
            },
            "required": [
                "serie",
                "fecha_inicio",
                "fecha_fin",
                "metrica"
            ]
        }
    }
]