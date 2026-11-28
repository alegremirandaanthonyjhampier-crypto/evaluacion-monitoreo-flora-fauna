# 5. Diccionario de Variables y Metadatos — DataSetPlantaciones.csv

**Fuente:** SERFOR — *Plantaciones forestales inscritas en el Registro Nacional de Plantaciones Forestales, por especie* (Plataforma Nacional de Datos Abiertos).

| Variable | Tipo esperado | Unidad / Formato | Descripción | Observaciones / Revisión |
| :--- | :--- | :--- | :--- | :--- |
| `ID_PLANTACION` | Entero / ID | Código numérico | Identificador de la inscripción de plantación forestal | Se repite en varias filas cuando una inscripción incluye distintas especies o tipos de plantación. |
| `PERIODO` | Entero / Año | `YYYY` | Año o periodo de reporte/inscripción | Verificar consistencia temporal y valores atípicos. |
| `DEPARTAMENTO` | Texto | Nombre geográfico | Departamento donde se ubica la plantación | Estandarizar mayúsculas/tildes y validar frente a `UBIGEO`. |
| `PROVINCIA` | Texto | Nombre geográfico | Provincia de ubicación de la plantación | Verificar correspondencia con `DEPARTAMENTO` y `UBIGEO`. |
| `DISTRITO` | Texto | Nombre geográfico | Distrito de ubicación de la plantación | Verificar correspondencia con `PROVINCIA` y `UBIGEO`. |
| `ARFFS` | Texto | Sigla / Nombre | Autoridad Regional Forestal y de Fauna Silvestre competente | Estandarizar denominaciones. |
| `UBIGEO` | Texto / Código | 6 dígitos (`DDPPDI`) | Código de ubicación geográfica oficial | Mantener formato texto/código y contrastar con ubicación administrativa. |
| `FINALIDAD` | Categórico | Texto | Finalidad declarada (Producción, Protección, Restauración) | Estandarizar categorías y revisar nulos. |
| `NUMERO_CERTIFICADO` | Texto / Código | Alfanumérico | Número de certificado de inscripción | Revisar duplicados o formatos distintos. |
| `TITULAR` | Texto | Nombre / Razón social | Persona natural o jurídica titular de la inscripción | Evaluar tratamiento de datos personales antes de publicar derivados. |
| `TIPO_PERSONA` | Categórico | Texto | Tipo de titular (Persona Natural, Persona Jurídica) | Estandarizar etiquetas. |
| `TIPO_DOCUMENTO` | Categórico | Código / Texto | Tipo de documento de identidad (DNI, RUC) | Evaluar pertinencia analítica y privacidad. |
| `NUMERO_DOCUMENTO` | Texto / ID | Numérico / Texto | Número de documento del titular | Dato sensible/identificador: valorar anonimización o exclusión en dataset analítico. |
| `REGIMEN_TENENCIA` | Categórico | Texto | Régimen de tenencia del predio/área | Estandarizar categorías. |
| `TIPO_PLANTACION` | Categórico | Texto | Tipo de plantación (Árboles, Cepas, Matas) | Clave para vincular con criterios de biomasa/carbono. |
| `ESPECIE` | Texto | Nombre científico / común | Especie forestal registrada en la inscripción | Estandarizar nombres y revisar abreviaturas o variantes. |
| `SUPERFICIE` | Numérico decimal | Hectáreas (`ha`) | Superficie asociada al registro | Puede repetirse el mismo valor en filas de un mismo `ID_PLANTACION`; no sumar sin validar la unidad de análisis. |
| `FECHA_CORTE` | Fecha / Entero | `YYYYMMDD` (en origen) | Fecha de corte de la información reportada | Convertir a formato de fecha estándar (`YYYY-MM-DD`). |
