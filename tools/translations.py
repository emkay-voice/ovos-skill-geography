# Copyright 2026 emkay-voice
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""The skill's texts in Emkay's other languages - Italian, Dutch,
Portuguese (Brazil and Portugal), Catalan, Galician and Basque - written
into locale/ next to the five the skill was made with.

    python tools/translations.py

The names (countries, currencies, languages, regions, capitals) come from
data/build_data.py; the "tell me about" vocabulary from tools/make_vocab.py.
Machine-assisted translations: corrections are welcome, here or through
OVOS Translate.
"""
import json
from pathlib import Path

LOCALE = Path(__file__).resolve().parents[1] / "locale"

T = {}

T["it-IT"] = {
    "about_country.dialog": ["{country} si trova in {continent}, ha come capitale {capital} e confina con {countries}"],
    "about_country_no_borders.dialog": ["{country} si trova in {continent}, ha come capitale {capital} e non confina con nessun altro paese"],
    "area_of.dialog": ["{country} ha una superficie di {area} chilometri quadrati"],
    "area_of.intent": ["quanto è grande {country}", "qual è la superficie di {country}"],
    "area_of_unknown.dialog": ["non ho dati sulla superficie di {country}"],
    "borders_of.dialog": ["{country} confina con {countries}"],
    "borders_of.intent": ["quali paesi confinano con {country}", "con quali paesi confina {country}"],
    "borders_of_none.dialog": ["{country} non ha confini terrestri con nessun altro paese"],
    "capital_of.dialog": ["la capitale di {country} è {capital}"],
    "capital_of.intent": ["qual è la capitale di {country}", "qual è la capitale del {country}", "capitale di {country}"],
    "capital_of_multi.dialog": ["{country} ha più di una capitale: {capitals}"],
    "continent_of.dialog": ["{country} si trova in {continent}"],
    "continent_of.intent": ["in quale continente si trova {country}", "in che continente è {country}"],
    "country_not_understood.dialog": ["non conosco un paese chiamato {country}"],
    "currency_of.dialog": ["la valuta di {country} è {currencies}"],
    "currency_of.intent": ["quale valuta usa {country}", "qual è la valuta di {country}"],
    "currency_of_unknown.dialog": ["non ho dati sulla valuta di {country}"],
    "language_of.dialog": ["in {country} si parla {languages}"],
    "language_of.intent": ["che lingua si parla in {country}", "quale lingua parlano in {country}"],
    "language_of_unknown.dialog": ["non ho dati sulla lingua di {country}"],
    "_skill": {"name": "Geografia",
               "description": "Fatti di geografia - capitali, continenti, confini, superficie, valuta e lingue dei 194 stati membri dell'ONU. Completamente offline.",
               "examples": ["qual è la capitale della Francia", "in quale continente si trova il Kenya",
                            "quali paesi confinano con la Germania", "quanto è grande il Brasile",
                            "quale valuta usa il Giappone", "parlami dell'Afghanistan"]},
}

T["nl-NL"] = {
    "about_country.dialog": ["{country} ligt in {continent}, heeft als hoofdstad {capital} en grenst aan {countries}"],
    "about_country_no_borders.dialog": ["{country} ligt in {continent}, heeft als hoofdstad {capital} en grenst aan geen enkel ander land"],
    "area_of.dialog": ["{country} heeft een oppervlakte van {area} vierkante kilometer"],
    "area_of.intent": ["hoe groot is {country}", "wat is de oppervlakte van {country}"],
    "area_of_unknown.dialog": ["ik heb geen gegevens over de oppervlakte van {country}"],
    "borders_of.dialog": ["{country} grenst aan {countries}"],
    "borders_of.intent": ["welke landen grenzen aan {country}", "aan welke landen grenst {country}"],
    "borders_of_none.dialog": ["{country} heeft geen landgrens met een ander land"],
    "capital_of.dialog": ["de hoofdstad van {country} is {capital}"],
    "capital_of.intent": ["wat is de hoofdstad van {country}", "hoe heet de hoofdstad van {country}"],
    "capital_of_multi.dialog": ["{country} heeft meer dan één hoofdstad: {capitals}"],
    "continent_of.dialog": ["{country} ligt in {continent}"],
    "continent_of.intent": ["in welk werelddeel ligt {country}", "op welk continent ligt {country}"],
    "country_not_understood.dialog": ["ik ken geen land dat {country} heet"],
    "currency_of.dialog": ["de munteenheid van {country} is de {currencies}"],
    "currency_of.intent": ["welke munt gebruikt {country}", "wat is de munteenheid van {country}"],
    "currency_of_unknown.dialog": ["ik heb geen gegevens over de munteenheid van {country}"],
    "language_of.dialog": ["in {country} spreekt men {languages}"],
    "language_of.intent": ["welke taal spreekt men in {country}", "welke taal wordt er gesproken in {country}"],
    "language_of_unknown.dialog": ["ik heb geen gegevens over de taal van {country}"],
    "_skill": {"name": "Aardrijkskunde",
               "description": "Feiten over aardrijkskunde - hoofdsteden, werelddelen, grenzen, oppervlakte, munteenheid en talen van de 194 lidstaten van de VN. Volledig offline.",
               "examples": ["wat is de hoofdstad van Frankrijk", "in welk werelddeel ligt Kenia",
                            "welke landen grenzen aan Duitsland", "hoe groot is Brazilië",
                            "welke munt gebruikt Japan", "vertel me over Afghanistan"]},
}

_PT_COMMON = {
    "about_country.dialog": ["{country} fica em {continent}, tem como capital {capital} e faz fronteira com {countries}"],
    "about_country_no_borders.dialog": ["{country} fica em {continent}, tem como capital {capital} e não faz fronteira com nenhum outro país"],
    "area_of.dialog": ["{country} tem uma área de {area} quilómetros quadrados"],
    "area_of.intent": ["qual é o tamanho de {country}", "qual é a área de {country}"],
    "area_of_unknown.dialog": ["não tenho dados sobre a área de {country}"],
    "borders_of.dialog": ["{country} faz fronteira com {countries}"],
    "borders_of.intent": ["que países fazem fronteira com {country}", "com que países {country} faz fronteira"],
    "borders_of_none.dialog": ["{country} não tem fronteira terrestre com nenhum outro país"],
    "capital_of.dialog": ["a capital de {country} é {capital}"],
    "capital_of.intent": ["qual é a capital de {country}", "qual é a capital do {country}", "qual é a capital da {country}"],
    "capital_of_multi.dialog": ["{country} tem mais de uma capital: {capitals}"],
    "continent_of.dialog": ["{country} fica em {continent}"],
    "continent_of.intent": ["em que continente fica {country}", "em que continente está {country}"],
    "country_not_understood.dialog": ["não conheço nenhum país chamado {country}"],
    "currency_of.dialog": ["a moeda de {country} é {currencies}"],
    "currency_of.intent": ["que moeda usa {country}", "qual é a moeda de {country}"],
    "currency_of_unknown.dialog": ["não tenho dados sobre a moeda de {country}"],
    "language_of.dialog": ["em {country} fala-se {languages}"],
    "language_of.intent": ["que língua se fala em {country}", "que idioma falam em {country}"],
    "language_of_unknown.dialog": ["não tenho dados sobre a língua de {country}"],
}
T["pt-PT"] = dict(_PT_COMMON, _skill={
    "name": "Geografia",
    "description": "Factos de geografia - capitais, continentes, fronteiras, área, moeda e línguas dos 194 estados membros da ONU. Totalmente offline.",
    "examples": ["qual é a capital da França", "em que continente fica o Quénia",
                 "que países fazem fronteira com a Alemanha", "qual é a área do Brasil",
                 "que moeda usa o Japão", "fala-me do Afeganistão"]})
T["pt-BR"] = dict(_PT_COMMON, **{
    "area_of.dialog": ["{country} tem uma área de {area} quilômetros quadrados"],
    "language_of.dialog": ["em {country} se fala {languages}"],
    "_skill": {"name": "Geografia",
               "description": "Fatos de geografia - capitais, continentes, fronteiras, área, moeda e idiomas dos 194 estados membros da ONU. Totalmente offline.",
               "examples": ["qual é a capital da França", "em que continente fica o Quênia",
                            "que países fazem fronteira com a Alemanha", "qual é a área do Brasil",
                            "que moeda usa o Japão", "me fale sobre o Afeganistão"]}})

T["ca-ES"] = {
    "about_country.dialog": ["{country} és a {continent}, té com a capital {capital} i fa frontera amb {countries}"],
    "about_country_no_borders.dialog": ["{country} és a {continent}, té com a capital {capital} i no fa frontera amb cap altre país"],
    "area_of.dialog": ["{country} té una superfície de {area} quilòmetres quadrats"],
    "area_of.intent": ["que gran és {country}", "quina és la superfície de {country}"],
    "area_of_unknown.dialog": ["no tinc dades de la superfície de {country}"],
    "borders_of.dialog": ["{country} fa frontera amb {countries}"],
    "borders_of.intent": ["quins països fan frontera amb {country}", "amb quins països fa frontera {country}"],
    "borders_of_none.dialog": ["{country} no té frontera terrestre amb cap altre país"],
    "capital_of.dialog": ["la capital de {country} és {capital}"],
    "capital_of.intent": ["quina és la capital de {country}", "com es diu la capital de {country}"],
    "capital_of_multi.dialog": ["{country} té més d'una capital: {capitals}"],
    "continent_of.dialog": ["{country} és a {continent}"],
    "continent_of.intent": ["a quin continent és {country}", "en quin continent és {country}"],
    "country_not_understood.dialog": ["no conec cap país que es digui {country}"],
    "currency_of.dialog": ["la moneda de {country} és {currencies}"],
    "currency_of.intent": ["quina moneda fa servir {country}", "quina és la moneda de {country}"],
    "currency_of_unknown.dialog": ["no tinc dades de la moneda de {country}"],
    "language_of.dialog": ["a {country} es parla {languages}"],
    "language_of.intent": ["quina llengua es parla a {country}", "quin idioma parlen a {country}"],
    "language_of_unknown.dialog": ["no tinc dades de la llengua de {country}"],
    "_skill": {"name": "Geografia",
               "description": "Dades de geografia - capitals, continents, fronteres, superfície, moneda i llengües dels 194 estats membres de l'ONU. Totalment fora de línia.",
               "examples": ["quina és la capital de França", "a quin continent és Kenya",
                            "quins països fan frontera amb Alemanya", "que gran és el Brasil",
                            "quina moneda fa servir el Japó", "parla'm de l'Afganistan"]},
}

T["gl-ES"] = {
    "about_country.dialog": ["{country} está en {continent}, ten como capital {capital} e fai fronteira con {countries}"],
    "about_country_no_borders.dialog": ["{country} está en {continent}, ten como capital {capital} e non fai fronteira con ningún outro país"],
    "area_of.dialog": ["{country} ten unha superficie de {area} quilómetros cadrados"],
    "area_of.intent": ["que grande é {country}", "cal é a superficie de {country}"],
    "area_of_unknown.dialog": ["non teño datos da superficie de {country}"],
    "borders_of.dialog": ["{country} fai fronteira con {countries}"],
    "borders_of.intent": ["que países fan fronteira con {country}", "con que países fai fronteira {country}"],
    "borders_of_none.dialog": ["{country} non ten fronteira terrestre con ningún outro país"],
    "capital_of.dialog": ["a capital de {country} é {capital}"],
    "capital_of.intent": ["cal é a capital de {country}", "como se chama a capital de {country}"],
    "capital_of_multi.dialog": ["{country} ten máis dunha capital: {capitals}"],
    "continent_of.dialog": ["{country} está en {continent}"],
    "continent_of.intent": ["en que continente está {country}", "en que continente queda {country}"],
    "country_not_understood.dialog": ["non coñezo ningún país chamado {country}"],
    "currency_of.dialog": ["a moeda de {country} é {currencies}"],
    "currency_of.intent": ["que moeda usa {country}", "cal é a moeda de {country}"],
    "currency_of_unknown.dialog": ["non teño datos da moeda de {country}"],
    "language_of.dialog": ["en {country} fálase {languages}"],
    "language_of.intent": ["que lingua se fala en {country}", "que idioma falan en {country}"],
    "language_of_unknown.dialog": ["non teño datos da lingua de {country}"],
    "_skill": {"name": "Xeografía",
               "description": "Datos de xeografía - capitais, continentes, fronteiras, superficie, moeda e linguas dos 194 estados membros da ONU. Totalmente sen conexión.",
               "examples": ["cal é a capital de Francia", "en que continente está Kenya",
                            "que países fan fronteira con Alemaña", "que grande é o Brasil",
                            "que moeda usa Xapón", "fálame de Afganistán"]},
}

# Basque inflects names with endings; the sentences are built so a name
# can stand as it is ("Frantzia: hiriburua Paris da").
T["eu-ES"] = {
    "about_country.dialog": ["{country}: {continent} kontinentean dago, hiriburua {capital} da, eta muga du honekin: {countries}"],
    "about_country_no_borders.dialog": ["{country}: {continent} kontinentean dago, hiriburua {capital} da, eta ez du lurreko mugarik beste inongo herrialderekin"],
    "area_of.dialog": ["{country}: {area} kilometro koadroko azalera du"],
    "area_of.intent": ["zein handia da {country}", "zein da {country} herrialdearen azalera"],
    "area_of_unknown.dialog": ["ez daukat azaleraren daturik herrialde honentzat: {country}"],
    "borders_of.dialog": ["{country}: muga du honekin: {countries}"],
    "borders_of.intent": ["zein herrialderekin du muga {country} herrialdeak", "zein herrialde daude {country} herrialdearen mugan"],
    "borders_of_none.dialog": ["{country}: ez du lurreko mugarik beste inongo herrialderekin"],
    "capital_of.dialog": ["{country}: hiriburua {capital} da"],
    "capital_of.intent": ["zein da {country} herrialdearen hiriburua", "{country} herrialdeko hiriburua"],
    "capital_of_multi.dialog": ["{country}: hiriburu bat baino gehiago ditu: {capitals}"],
    "continent_of.dialog": ["{country}: {continent} kontinentean dago"],
    "continent_of.intent": ["zein kontinentetan dago {country}", "zein kontinentetakoa da {country}"],
    "country_not_understood.dialog": ["ez dut ezagutzen izen hau duen herrialderik: {country}"],
    "currency_of.dialog": ["{country}: moneta {currencies} da"],
    "currency_of.intent": ["zein moneta erabiltzen du {country} herrialdeak", "zein da {country} herrialdearen moneta"],
    "currency_of_unknown.dialog": ["ez daukat monetaren daturik herrialde honentzat: {country}"],
    "language_of.dialog": ["{country}: hizkuntza hauek hitz egiten dira: {languages}"],
    "language_of.intent": ["zein hizkuntza hitz egiten da {country} herrialdean", "zer hizkuntza hitz egiten dute {country} herrialdean"],
    "language_of_unknown.dialog": ["ez daukat hizkuntzaren daturik herrialde honentzat: {country}"],
    "_skill": {"name": "Geografia",
               "description": "Geografiako datuak - NBEko 194 estatu kideen hiriburuak, kontinenteak, mugak, azalera, moneta eta hizkuntzak. Konexiorik gabe.",
               "examples": ["zein da Frantzia herrialdearen hiriburua", "zein kontinentetan dago Kenya",
                            "zein herrialderekin du muga Alemania herrialdeak", "zein handia da Brasil",
                            "zein moneta erabiltzen du Japonia herrialdeak"]},
}

# Swedish and Norwegian Bokmål: machine translated (emkay-voice/design#3), Norwegian
# from the Danish
T["sv-SE"] = {
    "about_country.dialog": ["{country} ligger i {continent}, har huvudstaden {capital} och gränsar till {countries}"],
    "about_country_no_borders.dialog": ["{country} ligger i {continent}, har huvudstaden {capital} och gränsar inte till något annat land"],
    "area_of.dialog": ["{country} har en yta på {area} kvadratkilometer"],
    "area_of.intent": ["hur stort är {country}", "vad är ytan på {country}"],
    "area_of_unknown.dialog": ["jag har inga uppgifter om ytan för {country}"],
    "borders_of.dialog": ["{country} gränsar till {countries}"],
    "borders_of.intent": ["vilka länder gränsar till {country}", "vilka länder gränsar {country} till"],
    "borders_of_none.dialog": ["{country} gränsar inte till något annat land"],
    "capital_of.dialog": ["huvudstaden i {country} är {capital}"],
    "capital_of.intent": ["vad är huvudstaden i {country}", "vad heter huvudstaden i {country}"],
    "capital_of_multi.dialog": ["{country} har flera huvudstäder: {capitals}"],
    "continent_of.dialog": ["{country} ligger i {continent}"],
    "continent_of.intent": ["vilken kontinent ligger {country} i", "vilken världsdel ligger {country} i"],
    "country_not_understood.dialog": ["jag känner inte till något land som heter {country}"],
    "currency_of.dialog": ["valutan i {country} är {currencies}"],
    "currency_of.intent": ["vilken valuta använder {country}", "vad är valutan i {country}"],
    "currency_of_unknown.dialog": ["jag har inga uppgifter om valutan för {country}"],
    "language_of.dialog": ["man talar {languages} i {country}"],
    "language_of.intent": ["vilket språk talar man i {country}", "vilket språk talas i {country}"],
    "language_of_unknown.dialog": ["jag har inga uppgifter om språket för {country}"],
    "_skill": {"name": "Geografi",
               "description": "Geografiska fakta – huvudstäder, kontinenter, gränser, yta, valuta och språk för FN:s 194 medlemsländer. Helt offline.",
               "examples": ["vad är huvudstaden i Frankrike", "vilken kontinent ligger Kenya i",
                            "vilka länder gränsar till Tyskland", "hur stort är Brasilien", "vilken valuta använder Japan"]},
}

T["nb-NO"] = {
    "about_country.dialog": ["{country} ligger i {continent}, har hovedstaden {capital} og grenser til {countries}"],
    "about_country_no_borders.dialog": ["{country} ligger i {continent}, har hovedstaden {capital} og grenser ikke til noe annet land"],
    "area_of.dialog": ["{country} har et areal på {area} kvadratkilometer"],
    "area_of.intent": ["hvor stort er {country}", "hva er arealet av {country}"],
    "area_of_unknown.dialog": ["jeg har ikke arealdata for {country}"],
    "borders_of.dialog": ["{country} grenser til {countries}"],
    "borders_of.intent": ["hvilke land grenser til {country}", "hvilke land grenser {country} til"],
    "borders_of_none.dialog": ["{country} grenser ikke til noe annet land"],
    "capital_of.dialog": ["hovedstaden i {country} er {capital}"],
    "capital_of.intent": ["hva er hovedstaden i {country}", "hva heter hovedstaden i {country}"],
    "capital_of_multi.dialog": ["{country} har flere hovedsteder: {capitals}"],
    "continent_of.dialog": ["{country} ligger i {continent}"],
    "continent_of.intent": ["hvilket kontinent ligger {country} i", "hvilken verdensdel ligger {country} i"],
    "country_not_understood.dialog": ["jeg kjenner ikke noe land som heter {country}"],
    "currency_of.dialog": ["valutaen i {country} er {currencies}"],
    "currency_of.intent": ["hvilken valuta bruker {country}", "hva er valutaen i {country}"],
    "currency_of_unknown.dialog": ["jeg har ikke valutadata for {country}"],
    "language_of.dialog": ["man snakker {languages} i {country}"],
    "language_of.intent": ["hvilket språk snakker man i {country}", "hvilket språk snakkes i {country}"],
    "language_of_unknown.dialog": ["jeg har ikke språkdata for {country}"],
    "_skill": {"name": "Geografi",
               "description": "Geografiske fakta – hovedsteder, kontinenter, grenser, areal, valuta og språk for FNs 194 medlemsland. Helt uten nett.",
               "examples": ["hva er hovedstaden i Frankrike", "hvilket kontinent ligger Kenya i",
                            "hvilke land grenser til Tyskland", "hvor stort er Brasil", "hvilken valuta bruker Japan"]},
}

# the "tell me about" phrases are in tools/make_vocab.py, which writes AboutCountry.voc


def main():
    en = json.loads((LOCALE / "en-US" / "skill.json").read_text(encoding="utf-8"))
    for lang, files in T.items():
        folder = LOCALE / lang
        folder.mkdir(exist_ok=True)
        for name, lines in files.items():
            if name.startswith("_"):
                continue
            (folder / name).write_text("\n".join(lines) + "\n", encoding="utf-8")
        meta = dict(en)
        meta.update(files["_skill"])
        meta["tags"] = en["tags"]
        (folder / "skill.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False) + "\n",
                                           encoding="utf-8")
        print(lang, len(files) - 1, "files")


if __name__ == "__main__":
    main()
