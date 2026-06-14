from datetime import datetime

########################################################################################################
### CAMPOS DE FECHA
########################################################################################################

CAMPOS_DE_FECHA_IADIZA = [
    'eventDate'
    'modified',
    'lastInterpreted',
    'lastParsed',
    'lastCrawled'
    ]

CAMPOS_DE_FECHA_INATURALIST = [
    'modified',
    'eventDate',
    'verbatimEventDate',
    'dateIdentified'
    ]

CAMPOS_DE_FECHA_XENOCANTO = [
    'eventDate',
    'verbatimEventDate'
    ]

########################################################################################################
### CAMPOS TAXONÓMICOS
########################################################################################################

CAMPOS_TAXONOMICOS_IADIZA = [
    'scientificName',
    # 'higherClassification', ### No tiene valores
    'kingdom',
    'phylum',
    'class',
    'order',
    # 'superfamily', ### No tiene valores
    'family',
    # 'subfamily', ### No tiene valores
    # 'tribe', ### No tiene valores
    # 'subtribe', ### No tiene valores
    'genus',
    # 'subgenus', ### No tiene valores
    'genericName',
    'specificEpithet',
    'infraspecificEpithet',
    'taxonRank',
    # 'verbatimTaxonRank', ### No tiene valores
    'taxonKey',
    'acceptedTaxonKey',
    'kingdomKey'
    'phylumKey'
    'classKey',
    'orderKey',
    'familyKey',
    'genusKey',
    'speciesKey',
    'species',
    'acceptedScientificName',
    'verbatimScientificName'
    ]

CAMPOS_TAXONOMICOS_INATURALIST = [
    'taxonID',
    'scientificName',
    'taxonRank',
    'kingdom',
    'phylum',
    'class',
    'order',
    'family',
    'genus'
    ]

CAMPOS_TAXONOMICOS_XENOCANTO = [
    'genus',
    'specificEpithet',
    'infraspecificEpithet',
    'scientificName',
    'taxonRank',
    'kingdom',
    'family',
    'higherClassification',
    'vernacularName',
    ]

########################################################################################################
### VALORES DE LONGITUD Y LATITUD DE SUDAMÉRICA
########################################################################################################

COORDENADAS_SUDAMERICA = {
    'LAT_MIN_SA' : -60,
    'LAT_MAX_SA' : 15,   
    'LON_MIN_SA' : -90,
    'LON_MAX_SA' : -30,
}

########################################################################################################
### VALORES DE COUNTRYCODE VALIDOS
########################################################################################################

ISO_3166_ALPHA2 = {
    "AR", "BR", "UY", "BO", "PY",
}

CODIGOS_ESPECIALES = {"ZZ", "XZ"}