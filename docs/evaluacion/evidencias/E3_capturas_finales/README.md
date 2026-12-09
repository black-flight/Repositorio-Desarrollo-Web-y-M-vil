# Evidencias visuales finales

Fecha de obtención: 03-12-2026.

## Escritorio

| Archivo | Evidencia |
|---|---|
| [8.png](8.png) | Catálogo de productos |
| [7.png](7.png) | Creación de pedido y consulta GraphQL |
| [6.png](6.png) | Pedido con pago pendiente |
| [5.png](5.png) | Pedido en estado listo |
| [4.png](4.png) | Comprobante comercial |

### Identificadores

- Pedido: ORD-087457C9D2D5
- Pago: PAY-A0D182291F5A
- Total: 24910 CLP
- Estado final observado: listo
- Operación de confirmación: df3ddbfd-1539-4f72-b0b3-fde0f342639a

## Móvil

| Archivo | Evidencia |
|---|---|
| [3.png](3.png) | Catálogo de productos |
| [2.png](2.png) | Pedido con pago confirmado |
| [1.png](1.png) | Comprobante comercial |

### Identificadores

- Pedido: ORD-2881799A1C5C
- Pago: PAY-1E2459B53878
- Total: 13800 CLP
- Estado final observado: pagado
- Operación de confirmación: d8054fb7-5c90-41cd-9481-2a050a9196a0

## Evidencias complementarias

- [Persistencia en MongoDB](../PERSISTENCIA_VISUAL_20261203_214829.txt)
- [Trazabilidad de operaciones](../TRAZABILIDAD_VISUAL_20261203_215300.txt)
- [Cierre de validación](../../CIERRE_VALIDACION_E3.md)
- [Matriz de trazabilidad](../../MATRIZ_TRAZABILIDAD_E3.csv)
- [Matriz ampliada](../../MATRIZ_AMPLIADA_E3.csv)

## Alcance

Las capturas corresponden a dos pedidos diferentes
realizados mediante la misma cuenta de cliente.

La visualización móvil se comprobó mediante emulación
del navegador con una resolución de 390 x 844 píxeles.

Los pagos corresponden al mecanismo de confirmación
simulada del sistema.

Los comprobantes comerciales no tienen carácter
tributario.

La persistencia de ambos pedidos, sus pagos y sus eventos
se comprobó mediante consultas independientes a MongoDB.

Posteriormente se verificó la conservación de estos
registros tras detener y recuperar la instalación principal.