# Registro de pruebas de la API de productos

La colección [thunder_collection_productos.json](./thunder_collection_productos.json) contiene las solicitudes para verificar autenticación JWT, lectura pública y escritura protegida de productos. Los códigos entre paréntesis también aparecen en los nombres de las solicitudes.

## Preparación

1. Iniciar el servidor: `python manage.py runserver`.
2. Importar `thunder_collection_productos.json` desde **Thunder Client → Collection → Import**.
3. Crear o activar un entorno en Thunder Client con estas variables:

| Variable | Valor |
|---|---|
| `username` | Usuario Django de pruebas |
| `password` | Contraseña de ese usuario |
| `accessToken` | Access JWT devuelto por `/api/token/` |
| `refreshToken` | Refresh JWT devuelto por `/api/token/` |
| `productoId` | ID de un producto existente para el GET de detalle |
| `productoCreadoId` | ID devuelto al ejecutar el POST válido |


## Matriz de solicitudes

| Solicitud | Autenticación | Esperado |
|---|---|---:|
| Obtener JWT (`POST /api/token/`) | Credenciales Django | `200` |
| Refrescar JWT (`POST /api/token/refresh/`) | Refresh token en el cuerpo | `200` |
| Listar (`GET /api/productos/`) | Pública | `200` |
| Detalle existente (`GET /api/productos/<id>/`) | Pública | `200` |
| Detalle inexistente | Pública | `404` |
| Crear producto válido (`POST`) | Access JWT | `201` |
| Crear producto inválido, por ejemplo precio negativo (`POST`) | Access JWT | `400` |
| Actualizar producto (`PUT` o `PATCH`) | Access JWT | `200` |
| Eliminar producto (`DELETE`) | Access JWT | `204` |
| `POST`, `PUT`, `PATCH` o `DELETE` sin token | Ninguna | `401` |

## Orden y limpieza de las pruebas manuales

- Ejecutar primero la obtención de token y copiar `access` y `refresh` al entorno activo.
- Usar un ID real para `productoId`; crear el producto de prueba y copiar su ID en `productoCreadoId` antes de actualizarlo.
- Ejecutar al menos un caso de cada fila de la matriz. Para confirmar que la rotación funciona, intentar reutilizar el refresh anterior debe ser rechazado.
- Al terminar, ejecutar **DELETE producto creado** con JWT válido. Confirmar con un GET de detalle que el producto eliminado responde `404`. Las solicitudes de escritura sin token no deberían crear ni modificar registros.

## Estado de validación

- **Automatizado:** `python manage.py test catalogo.tests.ProductoAPITests` pasó con 10 pruebas; `python manage.py check` no reportó problemas.
- **Archivo:** la colección se validó como JSON y contiene 14 solicitudes.
- **Thunder Client en interfaz:** pendiente de importación y ejecución manual. No se afirma que la colección se haya probado en vivo desde la interfaz.
- **PowerShell:** existe una guía alternativa en [probar_api_productos_curl.md](./probar_api_productos_curl.md). Usa `curl.exe` y objetos convertidos con `ConvertTo-Json -Compress` para evitar confundir el alias `curl` o pelear con comillas en cuerpos JSON.
- **Si PowerShell da problemas con las comillas:** importar y ejecutar la colección en Thunder Client es la alternativa prevista. En esta bitácora no se afirma que haya ocurrido un fallo real de `curl.exe`; registra el mensaje concreto si sucede durante la prueba manual.
