# Image sources and class justifications

This file lists every image of the training set (`data/train/`, 80 images) and the test set (`data/test/`, 40 photos).
All images come from Wikimedia Commons. Each is one exterior photo of a distinct building, freely licensed (CC BY / CC BY-SA / CC0 / FAL / public domain), and no building appears in both sets.
The stored file is a Commons thumbnail (at most 1024 px) of the original.
For each image: a link to the file in this repository, the Commons file page (source and license), the photographer, and the building's Wikipedia article, which was used to confirm its style.
The same information is in `train_manifest.csv` and `test_manifest.csv`.

Note on attribution: CC BY, CC BY-SA and FAL images must credit the author and license when redistributed.

## Contents
- [Training set](#training-set)
- [Test set](#test-set)

## Training set

80 images, 10 per style. Used for training and for selecting hyperparameters with 5-fold cross-validation.

### Gothic

#### [`train/gothic/01.jpg`](train/gothic/01.jpg): Cologne Cathedral (Cologne, Germany)

- **Image in this repository:** [train/gothic/01.jpg](train/gothic/01.jpg)
- **Source:** [File:Kölner Dom - Westfassade 2022 ohne Gerüst-0968 b.jpg](https://commons.wikimedia.org/wiki/File:K%C3%B6lner_Dom_-_Westfassade_2022_ohne_Ger%C3%BCst-0968_b.jpg)
- **Author:** Raimond Spekking
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Cologne_Cathedral
- **Why gothic:** High Gothic cathedral (begun 1248, completed 1880 to the medieval plans): twin openwork spires, pointed-arch portals and windows, pinnacles and flying buttresses over a vertical west front.

#### [`train/gothic/02.jpg`](train/gothic/02.jpg): Chartres Cathedral (Chartres, France)

- **Image in this repository:** [train/gothic/02.jpg](train/gothic/02.jpg)
- **Source:** [File:Notre Dame de Chartres.jpg](https://commons.wikimedia.org/wiki/File:Notre_Dame_de_Chartres.jpg)
- **Author:** Olvr
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Chartres_Cathedral
- **Why gothic:** Textbook early/High Gothic cathedral (rebuilt from 1194): pointed-arch nave, flying buttresses, rose window and a Flamboyant Gothic north spire.

#### [`train/gothic/03.jpg`](train/gothic/03.jpg): Salisbury Cathedral (Salisbury, England)

- **Image in this repository:** [train/gothic/03.jpg](train/gothic/03.jpg)
- **Source:** [File:SalisburyCathedral-wyrdlight-EastExt.jpg](https://commons.wikimedia.org/wiki/File:SalisburyCathedral-wyrdlight-EastExt.jpg)
- **Author:** Antony McCallum (WyrdLight.com)
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Salisbury_Cathedral
- **Why gothic:** Early English Gothic cathedral (1220-1258) with the tallest medieval spire in Britain, lancet windows, pointed arches and buttressed walls.

#### [`train/gothic/04.jpg`](train/gothic/04.jpg): Milan Cathedral (Milan, Italy)

- **Image in this repository:** [train/gothic/04.jpg](train/gothic/04.jpg)
- **Source:** [File:Milan Cathedral from Piazza del Duomo.jpg](https://commons.wikimedia.org/wiki/File:Milan_Cathedral_from_Piazza_del_Duomo.jpg)
- **Author:** Jiuguang Wang
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Milan_Cathedral
- **Why gothic:** Late Gothic (Rayonnant/International Gothic) cathedral: a forest of pinnacles and spires, pointed tracery windows and flying buttresses in marble.

#### [`train/gothic/05.jpg`](train/gothic/05.jpg): Reims Cathedral (Reims, France)

- **Image in this repository:** [train/gothic/05.jpg](train/gothic/05.jpg)
- **Source:** [File:Exterior view of the west facade of Notre-Dame Cathedral in Reims.jpg](https://commons.wikimedia.org/wiki/File:Exterior_view_of_the_west_facade_of_Notre-Dame_Cathedral_in_Reims.jpg)
- **Author:** Gennadii Saus i Segura
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Reims_Cathedral
- **Why gothic:** High Gothic coronation cathedral (13th c.): deep pointed portals with sculpture, gabled porches, rose window and tall twin towers.

#### [`train/gothic/06.jpg`](train/gothic/06.jpg): Burgos Cathedral (Burgos, Spain)

- **Image in this repository:** [train/gothic/06.jpg](train/gothic/06.jpg)
- **Source:** [File:FP Burgos Cathedral 2026 - West Façade.jpg](https://commons.wikimedia.org/wiki/File:FP_Burgos_Cathedral_2026_-_West_Fa%C3%A7ade.jpg)
- **Author:** Fernando
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Burgos_Cathedral
- **Why gothic:** French-influenced Gothic cathedral (begun 1221, UNESCO site): openwork Gothic spires, pinnacles, rose window and pointed portals on the west front.

#### [`train/gothic/07.jpg`](train/gothic/07.jpg): Amiens Cathedral (Amiens, France)

- **Image in this repository:** [train/gothic/07.jpg](train/gothic/07.jpg)
- **Source:** [File:0 Amiens - Cathédrale Notre-Dame (1).JPG](https://commons.wikimedia.org/wiki/File:0_Amiens_-_Cath%C3%A9drale_Notre-Dame_(1).JPG)
- **Author:** Jean-Pol GRANDMONT
- **License:** [CC BY 3.0](https://creativecommons.org/licenses/by/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Amiens_Cathedral
- **Why gothic:** Classic High Gothic cathedral (1220-1270), one of the tallest complete Gothic naves; west front with three deep pointed portals, gallery of kings and rose window.

#### [`train/gothic/08.jpg`](train/gothic/08.jpg): Seville Cathedral (Seville, Spain)

- **Image in this repository:** [train/gothic/08.jpg](train/gothic/08.jpg)
- **Source:** [File:Sevilla Cathedral - Southeast.jpg](https://commons.wikimedia.org/wiki/File:Sevilla_Cathedral_-_Southeast.jpg)
- **Author:** Ingo Mehling
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Seville_Cathedral
- **Why gothic:** Largest Gothic cathedral in the world (built 1401-1506): pointed windows, flying buttresses and pinnacles across a massive late Gothic body.

#### [`train/gothic/09.jpg`](train/gothic/09.jpg): St. Patrick's Cathedral (New York City) (New York City, USA)

- **Image in this repository:** [train/gothic/09.jpg](train/gothic/09.jpg)
- **Source:** [File:St. Patrick's Cathedral - 2026 (55284018525).jpg](https://commons.wikimedia.org/wiki/File:St._Patrick%27s_Cathedral_-_2026_(55284018525).jpg)
- **Author:** Ajay Suresh
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/St._Patrick's_Cathedral_(New_York_City)
- **Why gothic:** Gothic Revival cathedral (1858-1878) by James Renwick Jr., modeled on Cologne: twin pointed spires, lancet windows, tracery and pinnacles.

#### [`train/gothic/10.jpg`](train/gothic/10.jpg): Hungarian Parliament Building (Budapest, Hungary)

- **Image in this repository:** [train/gothic/10.jpg](train/gothic/10.jpg)
- **Source:** [File:Hungarian Parliament Building from across the Danube, 2025-01-11.jpg](https://commons.wikimedia.org/wiki/File:Hungarian_Parliament_Building_from_across_the_Danube,_2025-01-11.jpg)
- **Author:** Kilyann Le Hen
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Hungarian_Parliament_Building
- **Why gothic:** Gothic Revival parliament (1885-1904) modeled on the Palace of Westminster: pointed arches, pinnacles, buttresses and spires along the facade (dome aside, its vocabulary is Gothic).

### Romanesque

#### [`train/romanesque/01.jpg`](train/romanesque/01.jpg): Pisa Cathedral (Pisa, Italy)

- **Image in this repository:** [train/romanesque/01.jpg](train/romanesque/01.jpg)
- **Source:** [File:View of the Cathedral facade from the Baptistry (Pisa).jpg](https://commons.wikimedia.org/wiki/File:View_of_the_Cathedral_facade_from_the_Baptistry_(Pisa).jpg)
- **Author:** PaestumPaestum
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Pisa_Cathedral
- **Why romanesque:** Pisan Romanesque cathedral (begun 1063): round arches throughout, tiers of small arcaded galleries and blind arcades on the facade, no pointed arches.

#### [`train/romanesque/02.jpg`](train/romanesque/02.jpg): Speyer Cathedral (Speyer, Germany)

- **Image in this repository:** [train/romanesque/02.jpg](train/romanesque/02.jpg)
- **Source:** [File:Speyer dom 11.jpg](https://commons.wikimedia.org/wiki/File:Speyer_dom_11.jpg)
- **Author:** Sail over
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Speyer_Cathedral
- **Why romanesque:** Largest surviving Romanesque church (begun 1030, UNESCO site): massive walls, round-arched windows and dwarf galleries, multiple towers in red sandstone.

#### [`train/romanesque/03.jpg`](train/romanesque/03.jpg): Durham Cathedral (Durham, England)

- **Image in this repository:** [train/romanesque/03.jpg](train/romanesque/03.jpg)
- **Source:** [File:Durham MMB 02 Cathedral.jpg](https://commons.wikimedia.org/wiki/File:Durham_MMB_02_Cathedral.jpg)
- **Author:** mattbuck (category)
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Durham_Cathedral
- **Why romanesque:** Norman (English Romanesque) cathedral (begun 1093, UNESCO site): heavy massing, thick walls, round arches and solid square towers on a fortress-like site.

#### [`train/romanesque/04.jpg`](train/romanesque/04.jpg): Basilica of Saint-Sernin, Toulouse (Toulouse, France)

- **Image in this repository:** [train/romanesque/04.jpg](train/romanesque/04.jpg)
- **Source:** [File:Basilique Saint-Sernin de Toulouse - exposition ouest-1-.jpg](https://commons.wikimedia.org/wiki/File:Basilique_Saint-Sernin_de_Toulouse_-_exposition_ouest-1-.jpg)
- **Author:** Didier Descouens
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Basilica_of_Saint-Sernin,_Toulouse
- **Why romanesque:** Largest surviving Romanesque church in Europe (c. 1080-1120): brick and stone, round-arched openings, rounded apse/chapels and a stepped octagonal crossing tower.

#### [`train/romanesque/05.jpg`](train/romanesque/05.jpg): Maria Laach Abbey (Glees, Germany)

- **Image in this repository:** [train/romanesque/05.jpg](train/romanesque/05.jpg)
- **Source:** [File:Maria Laach 02.jpg](https://commons.wikimedia.org/wiki/File:Maria_Laach_02.jpg)
- **Author:** Nikanos
- **License:** [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5)
- **Wikipedia:** https://en.wikipedia.org/wiki/Maria_Laach_Abbey
- **Why romanesque:** High German Romanesque abbey church (1093-1216): round arches, small windows, Lombard bands and multiple towers with rhomboid helm roofs.

#### [`train/romanesque/06.jpg`](train/romanesque/06.jpg): Trinity Church (Boston) (Boston, USA)

- **Image in this repository:** [train/romanesque/06.jpg](train/romanesque/06.jpg)
- **Source:** [File:Trinity Church, Boston, Massachusetts LCCN2011630431.jpg](https://commons.wikimedia.org/wiki/File:Trinity_Church,_Boston,_Massachusetts_LCCN2011630431.jpg)
- **Author:** Carol M. Highsmith
- **License:** [Public domain](https://creativecommons.org/publicdomain/mark/1.0/)
- **Wikipedia:** https://en.wikipedia.org/wiki/Trinity_Church_(Boston)
- **Why romanesque:** Richardsonian Romanesque (Romanesque Revival, 1872-1877) by H. H. Richardson: heavy rough-faced masonry, round-arched portals in a deep porch and massive forms.

#### [`train/romanesque/07.jpg`](train/romanesque/07.jpg): Zamora Cathedral (Zamora, Spain)

- **Image in this repository:** [train/romanesque/07.jpg](train/romanesque/07.jpg)
- **Source:** [File:Zamora cathedral 2021 - north façade.jpg](https://commons.wikimedia.org/wiki/File:Zamora_cathedral_2021_-_north_fa%C3%A7ade.jpg)
- **Author:** Fernando
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Zamora_Cathedral
- **Why romanesque:** Romanesque cathedral (1151-1174): thick masonry walls, round arches and a heavy square bell tower; the Byzantine-influenced dome is a Zamora Romanesque hallmark.

#### [`train/romanesque/08.jpg`](train/romanesque/08.jpg): Lund Cathedral (Lund, Sweden)

- **Image in this repository:** [train/romanesque/08.jpg](train/romanesque/08.jpg)
- **Source:** [File:Lunds domkyrka augusti 2012.jpg](https://commons.wikimedia.org/wiki/File:Lunds_domkyrka_augusti_2012.jpg)
- **Author:** Jorchr
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Lund_Cathedral
- **Why romanesque:** Romanesque cathedral (consecrated 1145), the main Romanesque building in Scandinavia: twin towers, round-arched windows and arcading, massive stone walls.

#### [`train/romanesque/09.jpg`](train/romanesque/09.jpg): Basilica of Sant'Ambrogio (Milan, Italy)

- **Image in this repository:** [train/romanesque/09.jpg](train/romanesque/09.jpg)
- **Source:** [File:San Ambrosio 00.jpg](https://commons.wikimedia.org/wiki/File:San_Ambrosio_00.jpg)
- **Author:** Novellón
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Basilica_of_Sant'Ambrogio
- **Why romanesque:** Lombard Romanesque basilica (rebuilt 11th-12th c.), the prototype of the style: red-brick, round-arched atrium and facade, plain bell towers with Lombard bands.

#### [`train/romanesque/10.jpg`](train/romanesque/10.jpg): St. Michael's Church, Hildesheim (Hildesheim, Germany)

- **Image in this repository:** [train/romanesque/10.jpg](train/romanesque/10.jpg)
- **Source:** [File:St Michaels Church Hildesheim.jpg](https://commons.wikimedia.org/wiki/File:St_Michaels_Church_Hildesheim.jpg)
- **Author:** Heinz-Josef Lücking
- **License:** [CC BY-SA 3.0 de](https://creativecommons.org/licenses/by-sa/3.0/de/deed.en)
- **Wikipedia:** https://en.wikipedia.org/wiki/St._Michael's_Church,_Hildesheim
- **Why romanesque:** Ottonian / early Romanesque church (1010-1033, UNESCO site): double-choir plan, round arches, and multiple squat towers on blocky, symmetrical massing.

### Baroque

#### [`train/baroque/01.jpg`](train/baroque/01.jpg): Karlskirche (Vienna, Austria)

- **Image in this repository:** [train/baroque/01.jpg](train/baroque/01.jpg)
- **Source:** [File:Karlskirche Abendsonne 1.jpg](https://commons.wikimedia.org/wiki/File:Karlskirche_Abendsonne_1.jpg)
- **Author:** Thomas Ledl
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Karlskirche
- **Why baroque:** Viennese High Baroque church (1716-1737) by Fischer von Erlach: large oval dome, columned portico and two Trajan-like columns, dramatic sculptural composition.

#### [`train/baroque/02.jpg`](train/baroque/02.jpg): St Paul's Cathedral (London, England)

- **Image in this repository:** [train/baroque/02.jpg](train/baroque/02.jpg)
- **Source:** [File:St Pauls aerial (cropped).jpg](https://commons.wikimedia.org/wiki/File:St_Pauls_aerial_(cropped).jpg)
- **Author:** Mark Fosh
- **License:** [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/St_Paul's_Cathedral
- **Why baroque:** English Baroque cathedral (1675-1710) by Christopher Wren: great dome over a drum, paired-column porticos and Baroque west towers.

#### [`train/baroque/03.jpg`](train/baroque/03.jpg): Santa Maria della Salute (Venice, Italy)

- **Image in this repository:** [train/baroque/03.jpg](train/baroque/03.jpg)
- **Source:** [File:Santa Maria della Salute from Hotel Monaco.jpg](https://commons.wikimedia.org/wiki/File:Santa_Maria_della_Salute_from_Hotel_Monaco.jpg)
- **Author:** Wolfgang Moroder
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Santa_Maria_della_Salute
- **Why baroque:** Venetian Baroque basilica (1631-1687) by Longhena: octagonal plan under a large dome with huge scroll volutes, sculpture-crowded exterior.

#### [`train/baroque/04.jpg`](train/baroque/04.jpg): Cathedral Basilica of Zacatecas (Zacatecas, Mexico)

- **Image in this repository:** [train/baroque/04.jpg](train/baroque/04.jpg)
- **Source:** [File:2008 08 16 Zacatecas (3).JPG](https://commons.wikimedia.org/wiki/File:2008_08_16_Zacatecas_(3).JPG)
- **Author:** Elias Zamora
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Cathedral_Basilica_of_Zacatecas
- **Why baroque:** Mexican Churrigueresque (ultra-Baroque) cathedral (1730-1752): extremely dense carved ornament on the facade and an elaborately carved bell tower in pink stone.

#### [`train/baroque/05.jpg`](train/baroque/05.jpg): Frauenkirche, Dresden (Dresden, Germany)

- **Image in this repository:** [train/baroque/05.jpg](train/baroque/05.jpg)
- **Source:** [File:100130 150006 Dresden Frauenkirche winter blue sky-2.jpg](https://commons.wikimedia.org/wiki/File:100130_150006_Dresden_Frauenkirche_winter_blue_sky-2.jpg)
- **Author:** Netopyr
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Frauenkirche,_Dresden
- **Why baroque:** Baroque Lutheran church (1726-1743, rebuilt 2005) by George Bähr: monumental bell-shaped stone dome, curving facades and corner towers.

#### [`train/baroque/06.jpg`](train/baroque/06.jpg): Melk Abbey (Melk, Austria)

- **Image in this repository:** [train/baroque/06.jpg](train/baroque/06.jpg)
- **Source:** [File:Stift Melk, Westansicht.jpg](https://commons.wikimedia.org/wiki/File:Stift_Melk,_Westansicht.jpg)
- **Author:** Thomas Ledl
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Melk_Abbey
- **Why baroque:** Austrian Baroque Benedictine abbey (1702-1736) by Jakob Prandtauer: twin towers and a dome with onion-shaped Baroque caps, yellow ochre facades, dramatic hilltop siting.

#### [`train/baroque/07.jpg`](train/baroque/07.jpg): Sant'Agnese in Agone (Rome, Italy)

- **Image in this repository:** [train/baroque/07.jpg](train/baroque/07.jpg)
- **Source:** [File:Façade of Sant'Agnese in Agone, Rome, Italy.jpg](https://commons.wikimedia.org/wiki/File:Fa%C3%A7ade_of_Sant%27Agnese_in_Agone,_Rome,_Italy.jpg)
- **Author:** Julian Lupyan
- **License:** [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en)
- **Wikipedia:** https://en.wikipedia.org/wiki/Sant'Agnese_in_Agone
- **Why baroque:** Roman High Baroque church (1652-1672) by Borromini: concave facade flanked by twin bell towers around a tall dome, a key work of the style.

#### [`train/baroque/08.jpg`](train/baroque/08.jpg): Würzburg Residence (Würzburg, Germany)

- **Image in this repository:** [train/baroque/08.jpg](train/baroque/08.jpg)
- **Source:** [File:Residencia, Wurzburgo, Alemania, 2025-10-03, DD 104.jpg](https://commons.wikimedia.org/wiki/File:Residencia,_Wurzburgo,_Alemania,_2025-10-03,_DD_104.jpg)
- **Author:** Diego Delso
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/W%C3%BCrzburg_Residence
- **Why baroque:** South German Baroque palace (1720-1744) by Balthasar Neumann (UNESCO site): long symmetrical facade, central projecting pavilion, rich pilasters and statues.

#### [`train/baroque/09.jpg`](train/baroque/09.jpg): Santiago de Compostela Cathedral (Santiago de Compostela, Spain)

- **Image in this repository:** [train/baroque/09.jpg](train/baroque/09.jpg)
- **Source:** [File:Santiago cathedral 2021.jpg](https://commons.wikimedia.org/wiki/File:Santiago_cathedral_2021.jpg)
- **Author:** Fernando
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Santiago_de_Compostela_Cathedral
- **Why baroque:** Obradoiro facade (1738-1750) by Fernando de Casas Novoa, a masterpiece of Spanish Baroque: tall towers and densely ornamented layered stonework (the church inside is Romanesque; the visible exterior is Baroque).

#### [`train/baroque/10.jpg`](train/baroque/10.jpg): Wilanów Palace (Warsaw, Poland)

- **Image in this repository:** [train/baroque/10.jpg](train/baroque/10.jpg)
- **Source:** [File:Garden facade of the Wilanów Palace, 2019, 02.jpg](https://commons.wikimedia.org/wiki/File:Garden_facade_of_the_Wilan%C3%B3w_Palace,_2019,_02.jpg)
- **Author:** Chris Olszewski
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Wilan%C3%B3w_Palace
- **Why baroque:** Polish Baroque royal palace (1677-1696) for King John III Sobieski: symmetrical corps de logis with towers, sculpture, pilasters and ornate roofline.

### Neoclassical

#### [`train/neoclassical/01.jpg`](train/neoclassical/01.jpg): Panthéon (Paris, France)

- **Image in this repository:** [train/neoclassical/01.jpg](train/neoclassical/01.jpg)
- **Source:** [File:Pantheon of Paris 007.JPG](https://commons.wikimedia.org/wiki/File:Pantheon_of_Paris_007.JPG)
- **Author:** Moonik
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Panth%C3%A9on
- **Why neoclassical:** French Neoclassical church/mausoleum (1758-1790) by Soufflot: Corinthian portico with triangular pediment, colonnaded drum and dome modeled on classical temples.

#### [`train/neoclassical/02.jpg`](train/neoclassical/02.jpg): United States Capitol (Washington, D.C., USA)

- **Image in this repository:** [train/neoclassical/02.jpg](train/neoclassical/02.jpg)
- **Source:** [File:US Capitol east side.JPG](https://commons.wikimedia.org/wiki/File:US_Capitol_east_side.JPG)
- **Author:** Martin Falbisoner
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/United_States_Capitol
- **Why neoclassical:** American Neoclassical capitol (1793-1866): central dome on a colonnaded drum, symmetrical wings with Corinthian porticos and pediments.

#### [`train/neoclassical/03.jpg`](train/neoclassical/03.jpg): Altes Museum (Berlin, Germany)

- **Image in this repository:** [train/neoclassical/03.jpg](train/neoclassical/03.jpg)
- **Source:** [File:Altes Museum (Berlin) (6339770591).jpg](https://commons.wikimedia.org/wiki/File:Altes_Museum_(Berlin)_(6339770591).jpg)
- **Author:** Jean-Pierre Dalbéra from Paris, France
- **License:** [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Altes_Museum
- **Why neoclassical:** German Neoclassical museum (1823-1830) by Schinkel: a long colonnade of 18 Ionic columns on a raised base, strict symmetry and plain classical volumes.

#### [`train/neoclassical/04.jpg`](train/neoclassical/04.jpg): British Museum (London, England)

- **Image in this repository:** [train/neoclassical/04.jpg](train/neoclassical/04.jpg)
- **Source:** [File:British Museum from NE 2.JPG](https://commons.wikimedia.org/wiki/File:British_Museum_from_NE_2.JPG)
- **Author:** Ham
- **License:** [CC BY-SA 3.0](http://creativecommons.org/licenses/by-sa/3.0/)
- **Wikipedia:** https://en.wikipedia.org/wiki/British_Museum
- **Why neoclassical:** Greek Revival (Neoclassical) museum (1823-1852) by Robert Smirke: south front with a colonnade of 44 Ionic columns and a central pedimented portico.

#### [`train/neoclassical/05.jpg`](train/neoclassical/05.jpg): La Madeleine, Paris (Paris, France)

- **Image in this repository:** [train/neoclassical/05.jpg](train/neoclassical/05.jpg)
- **Source:** [File:Eglise de la Madeleine 2024.jpg](https://commons.wikimedia.org/wiki/File:Eglise_de_la_Madeleine_2024.jpg)
- **Author:** Callaway Kosine – de Suzannet
- **License:** [CC BY 3.0](https://creativecommons.org/licenses/by/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/La_Madeleine,_Paris
- **Why neoclassical:** Neoclassical church (completed 1842) built as a Roman Corinthian temple: 52 Corinthian columns surrounding the building, pediment with sculpted frieze.

#### [`train/neoclassical/06.jpg`](train/neoclassical/06.jpg): Lincoln Memorial (Washington, D.C., USA)

- **Image in this repository:** [train/neoclassical/06.jpg](train/neoclassical/06.jpg)
- **Source:** [File:Lincoln Memorial east side.JPG](https://commons.wikimedia.org/wiki/File:Lincoln_Memorial_east_side.JPG)
- **Author:** Martin Falbisoner
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Lincoln_Memorial
- **Why neoclassical:** Neoclassical/Greek Revival memorial (1914-1922) designed as a Doric temple: 36 Doric columns, plain entablature and a raised stylobate.

#### [`train/neoclassical/07.jpg`](train/neoclassical/07.jpg): Helsinki Cathedral (Helsinki, Finland)

- **Image in this repository:** [train/neoclassical/07.jpg](train/neoclassical/07.jpg)
- **Source:** [File:Kirkko3.png](https://commons.wikimedia.org/wiki/File:Kirkko3.png)
- **Author:** Manster323
- **License:** [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en)
- **Wikipedia:** https://en.wikipedia.org/wiki/Helsinki_Cathedral
- **Why neoclassical:** Neoclassical Lutheran cathedral (1830-1852) by C. L. Engel: Corinthian porticos with pediments on a Greek-cross plan, central dome, white walls.

#### [`train/neoclassical/08.jpg`](train/neoclassical/08.jpg): Bolshoi Theatre (Moscow, Russia)

- **Image in this repository:** [train/neoclassical/08.jpg](train/neoclassical/08.jpg)
- **Source:** [File:Moscow-Bolshoi-Theare-1.jpg](https://commons.wikimedia.org/wiki/File:Moscow-Bolshoi-Theare-1.jpg)
- **Author:** DmitriyGuryanov
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Bolshoi_Theatre
- **Why neoclassical:** Neoclassical theatre (1825, rebuilt 1856) by Osip Bove/Alberto Cavos: eight-column portico with pediment, symmetrical facade.

#### [`train/neoclassical/09.jpg`](train/neoclassical/09.jpg): Museo del Prado (Madrid, Spain)

- **Image in this repository:** [train/neoclassical/09.jpg](train/neoclassical/09.jpg)
- **Source:** [File:Museo del Prado 2016 (25185969599).jpg](https://commons.wikimedia.org/wiki/File:Museo_del_Prado_2016_(25185969599).jpg)
- **Author:** Emilio J. Rodríguez Posada
- **License:** [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Museo_del_Prado
- **Why neoclassical:** Spanish Neoclassical museum building (1785-1819) by Juan de Villanueva: Doric portico, colonnades and restrained classical facade.

#### [`train/neoclassical/10.jpg`](train/neoclassical/10.jpg): Walhalla (Donaustauf, Germany)

- **Image in this repository:** [train/neoclassical/10.jpg](train/neoclassical/10.jpg)
- **Source:** [File:Walhalla wie Parthenon zu Ehren bedeutender Personen - erbaut 1842 - König Ludwig I - Foto Wolfgang Pehlemann DSCN2430.jpg](https://commons.wikimedia.org/wiki/File:Walhalla_wie_Parthenon_zu_Ehren_bedeutender_Personen_-_erbaut_1842_-_K%C3%B6nig_Ludwig_I_-_Foto_Wolfgang_Pehlemann_DSCN2430.jpg)
- **Author:** Wolfgang Pehlemann
- **License:** [CC BY-SA 3.0 de](https://creativecommons.org/licenses/by-sa/3.0/de/deed.en)
- **Wikipedia:** https://en.wikipedia.org/wiki/Walhalla_(memorial)
- **Why neoclassical:** Greek Revival (Neoclassical) hall of fame (1830-1842) by Leo von Klenze, modeled on the Parthenon: Doric peripteral temple on a stepped base.

### Georgian / Colonial Revival

#### [`train/georgian_colonial_revival/01.jpg`](train/georgian_colonial_revival/01.jpg): Independence Hall (Philadelphia, USA)

- **Image in this repository:** [train/georgian_colonial_revival/01.jpg](train/georgian_colonial_revival/01.jpg)
- **Source:** [File:Independence Hall.jpg](https://commons.wikimedia.org/wiki/File:Independence_Hall.jpg)
- **Author:** Rdsmith4
- **License:** [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5)
- **Wikipedia:** https://en.wikipedia.org/wiki/Independence_Hall
- **Why georgian_colonial_revival:** American Georgian (1732-1753): symmetrical red-brick facade, multi-pane sash windows, central doorway and a white classical steeple, the core vocabulary of the style.

#### [`train/georgian_colonial_revival/02.jpg`](train/georgian_colonial_revival/02.jpg): Drayton Hall (Charleston, South Carolina, USA)

- **Image in this repository:** [train/georgian_colonial_revival/02.jpg](train/georgian_colonial_revival/02.jpg)
- **Source:** [File:Drayton Hall 2007.jpg](https://commons.wikimedia.org/wiki/File:Drayton_Hall_2007.jpg)
- **Author:** Goingstuckey
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Drayton_Hall
- **Why georgian_colonial_revival:** Palladian Georgian plantation house (c. 1738-1742), one of the earliest in America: symmetrical red brick, two-storey pedimented portico, sash windows.

#### [`train/georgian_colonial_revival/03.jpg`](train/georgian_colonial_revival/03.jpg): Westover Plantation (Charles City County, Virginia, USA)

- **Image in this repository:** [train/georgian_colonial_revival/03.jpg](train/georgian_colonial_revival/03.jpg)
- **Source:** [File:WestoverPlantationSEGL.jpg](https://commons.wikimedia.org/wiki/File:WestoverPlantationSEGL.jpg)
- **Author:** Stephen Lea
- **License:** [CC BY-SA 3.0](http://creativecommons.org/licenses/by-sa/3.0/)
- **Wikipedia:** https://en.wikipedia.org/wiki/Westover_Plantation
- **Why georgian_colonial_revival:** Georgian plantation house (c. 1750): symmetrical red-brick facade, hipped roof with dormers, tall chimneys and regular sash windows.

#### [`train/georgian_colonial_revival/04.jpg`](train/georgian_colonial_revival/04.jpg): Nassau Hall (Princeton, New Jersey, USA)

- **Image in this repository:** [train/georgian_colonial_revival/04.jpg](train/georgian_colonial_revival/04.jpg)
- **Source:** [File:Cannon Green and Nassau Hall, Princeton University.jpg](https://commons.wikimedia.org/wiki/File:Cannon_Green_and_Nassau_Hall,_Princeton_University.jpg)
- **Author:** Ken Lund
- **License:** [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Nassau_Hall
- **Why georgian_colonial_revival:** Georgian college building (1756) at Princeton: long symmetrical stone block with a central pavilion, regular sash windows and a cupola.

#### [`train/georgian_colonial_revival/05.jpg`](train/georgian_colonial_revival/05.jpg): Old State House (Boston) (Boston, USA)

- **Image in this repository:** [train/georgian_colonial_revival/05.jpg](train/georgian_colonial_revival/05.jpg)
- **Source:** [File:Old State House, Washington St, Boston (493457) (10773321993).jpg](https://commons.wikimedia.org/wiki/File:Old_State_House,_Washington_St,_Boston_(493457)_(10773321993).jpg)
- **Author:** Robert Linsdell from St. Andrews, Canada
- **License:** [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Old_State_House_(Boston)
- **Why georgian_colonial_revival:** Georgian public building (1713): red-brick gabled block with stepped gable ends, sash windows, balcony and a classical tower/cupola.

#### [`train/georgian_colonial_revival/06.jpg`](train/georgian_colonial_revival/06.jpg): Baker-Berry Library (Hanover, New Hampshire, USA)

- **Image in this repository:** [train/georgian_colonial_revival/06.jpg](train/georgian_colonial_revival/06.jpg)
- **Source:** [File:Baker-Library-Dartmouth-College-Hanover-New-Hampshire-05-2018a.jpg](https://commons.wikimedia.org/wiki/File:Baker-Library-Dartmouth-College-Hanover-New-Hampshire-05-2018a.jpg)
- **Author:** Gunnar Klack
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Baker-Berry_Library
- **Why georgian_colonial_revival:** Colonial Revival library (1928) modeled on Independence Hall: red brick, symmetrical wings, white trim, multi-pane windows and a white cupola.

#### [`train/georgian_colonial_revival/07.jpg`](train/georgian_colonial_revival/07.jpg): Hyde Park Barracks, Sydney (Sydney, Australia)

- **Image in this repository:** [train/georgian_colonial_revival/07.jpg](train/georgian_colonial_revival/07.jpg)
- **Source:** [File:HydeParkBarracks.JPG](https://commons.wikimedia.org/wiki/File:HydeParkBarracks.JPG)
- **Author:** The original uploader was J Bar at English Wikipedia.
- **License:** [CC BY-SA 3.0](http://creativecommons.org/licenses/by-sa/3.0/)
- **Wikipedia:** https://en.wikipedia.org/wiki/Hyde_Park_Barracks,_Sydney
- **Why georgian_colonial_revival:** Colonial Georgian building (1817-1819) by Francis Greenway (UNESCO site): symmetrical brick facade with central pediment, regular sash windows.

#### [`train/georgian_colonial_revival/08.jpg`](train/georgian_colonial_revival/08.jpg): Lamb House (Rye, England)

- **Image in this repository:** [train/georgian_colonial_revival/08.jpg](train/georgian_colonial_revival/08.jpg)
- **Source:** [File:LAMB HOUSE, RYE, ENGLAND.jpg](https://commons.wikimedia.org/wiki/File:LAMB_HOUSE,_RYE,_ENGLAND.jpg)
- **Author:** Jerrye & Roy Klotz, MD
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Lamb_House
- **Why georgian_colonial_revival:** Georgian townhouse (1722-1723): symmetrical red-brick front, sash windows, pedimented doorcase, the typical English Georgian house.

#### [`train/georgian_colonial_revival/09.jpg`](train/georgian_colonial_revival/09.jpg): Chase–Lloyd House (Annapolis, Maryland, USA)

- **Image in this repository:** [train/georgian_colonial_revival/09.jpg](train/georgian_colonial_revival/09.jpg)
- **Source:** [File:Chase-Lloyd House Jul 09.JPG](https://commons.wikimedia.org/wiki/File:Chase-Lloyd_House_Jul_09.JPG)
- **Author:** Pubdog (talk)
- **License:** Public domain
- **Wikipedia:** https://en.wikipedia.org/wiki/Chase%E2%80%93Lloyd_House
- **Why georgian_colonial_revival:** Georgian mansion (1769-1774); Wikipedia: 'one of the first brick three-story Georgian mansions to be built in the Thirteen Colonies, and is one of the finest examples of the style'. Symmetrical red-brick facade, central pedimented bay, regular sash windows.

#### [`train/georgian_colonial_revival/10.jpg`](train/georgian_colonial_revival/10.jpg): Mount Pleasant (Philadelphia) (Philadelphia, Pennsylvania, USA)

- **Image in this repository:** [train/georgian_colonial_revival/10.jpg](train/georgian_colonial_revival/10.jpg)
- **Source:** [File:A572, Mount Pleasant Mansion, Fairmount Park, Philadelphia, Pennsylvania, United States, 2017.jpg](https://commons.wikimedia.org/wiki/File:A572,_Mount_Pleasant_Mansion,_Fairmount_Park,_Philadelphia,_Pennsylvania,_United_States,_2017.jpg)
- **Author:** Brian W. Schaller
- **License:** [FAL](http://artlibre.org/licence/lal/en)
- **Wikipedia:** https://en.wikipedia.org/wiki/Mount_Pleasant_(Philadelphia)
- **Why georgian_colonial_revival:** Georgian mansion (1760s); Wikipedia: 'The Georgian mansion has an entrance topped by a pediment supported by Doric columns'. Symmetrical five-bay facade, hipped roof with balustrade, flanking dependencies.

### Victorian

#### [`train/victorian/01.jpg`](train/victorian/01.jpg): Carson Mansion (Eureka, California, USA)

- **Image in this repository:** [train/victorian/01.jpg](train/victorian/01.jpg)
- **Source:** [File:EurekaHistoricDistrict-CarsonMansion2.jpg](https://commons.wikimedia.org/wiki/File:EurekaHistoricDistrict-CarsonMansion2.jpg)
- **Author:** Burley Packwood
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Carson_Mansion
- **Why victorian:** Queen Anne Victorian mansion (1884-1886): asymmetrical massing, turrets and towers, steep gables, ornate spindlework and a mix of textures.

#### [`train/victorian/02.jpg`](train/victorian/02.jpg): Haas–Lilienthal House (San Francisco, USA)

- **Image in this repository:** [train/victorian/02.jpg](train/victorian/02.jpg)
- **Source:** [File:Haas-Lilienthal House exterior 2025.jpg](https://commons.wikimedia.org/wiki/File:Haas-Lilienthal_House_exterior_2025.jpg)
- **Author:** Ppienovagem
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Haas%E2%80%93Lilienthal_House
- **Why victorian:** Queen Anne Victorian house (1886) in San Francisco: corner turret, bay windows, decorative shingles and asymmetrical gables.

#### [`train/victorian/03.jpg`](train/victorian/03.jpg): Victoria Mansion (Portland, Maine, USA)

- **Image in this repository:** [train/victorian/03.jpg](train/victorian/03.jpg)
- **Source:** [File:Victoria Mansion, Portland, Maine USA.jpg](https://commons.wikimedia.org/wiki/File:Victoria_Mansion,_Portland,_Maine_USA.jpg)
- **Author:** Staib at English Wikipedia
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Victoria_Mansion
- **Why victorian:** Italianate Victorian villa (1858-1860): square tower, low-pitched roof with deep bracketed eaves, arched windows and ornate porches.

#### [`train/victorian/04.jpg`](train/victorian/04.jpg): Craigdarroch Castle (Victoria, British Columbia, Canada)

- **Image in this repository:** [train/victorian/04.jpg](train/victorian/04.jpg)
- **Source:** [File:Craigdarroch Castle just after sunset - view from the south, Victoria, Canada 01.jpg](https://commons.wikimedia.org/wiki/File:Craigdarroch_Castle_just_after_sunset_-_view_from_the_south,_Victoria,_Canada_01.jpg)
- **Author:** Michal Klajban
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Craigdarroch_Castle
- **Why victorian:** Victorian (Richardsonian / Scottish Baronial influenced) mansion (1887-1890): asymmetrical, irregular roofline with steep red gables, chimneys, turrets and a wraparound veranda.

#### [`train/victorian/05.jpg`](train/victorian/05.jpg): Molly Brown House (Denver, USA)

- **Image in this repository:** [train/victorian/05.jpg](train/victorian/05.jpg)
- **Source:** [File:MollyBrownHouseMuseum exterior.jpg](https://commons.wikimedia.org/wiki/File:MollyBrownHouseMuseum_exterior.jpg)
- **Author:** Apw250
- **License:** [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en)
- **Wikipedia:** https://en.wikipedia.org/wiki/Molly_Brown_House
- **Why victorian:** Queen Anne Victorian house (1889): rough stone base, steep gabled roof, decorative woodwork, asymmetrical massing.

#### [`train/victorian/06.jpg`](train/victorian/06.jpg): Emlen Physick Estate (Cape May, New Jersey, USA)

- **Image in this repository:** [train/victorian/06.jpg](train/victorian/06.jpg)
- **Source:** [File:Emlen-physick-estate.jpg](https://commons.wikimedia.org/wiki/File:Emlen-physick-estate.jpg)
- **Author:** Staib
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Emlen_Physick_Estate
- **Why victorian:** Stick-style Victorian house (1879) by Frank Furness: exposed decorative stickwork, steep red roofs, big brackets and wraparound porches.

#### [`train/victorian/07.jpg`](train/victorian/07.jpg): Gingerbread Mansion (Ferndale, California, USA)

- **Image in this repository:** [train/victorian/07.jpg](train/victorian/07.jpg)
- **Source:** [File:Ferndale CA Gingerbread Mansion 2014.jpg](https://commons.wikimedia.org/wiki/File:Ferndale_CA_Gingerbread_Mansion_2014.jpg)
- **Author:** Ellin Beltz
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Gingerbread_Mansion
- **Why victorian:** Queen Anne / Eastlake Victorian house (1899): turret, steep gables, ornate spindlework and gingerbread trim.

#### [`train/victorian/08.jpg`](train/victorian/08.jpg): Labassa (Melbourne, Australia)

- **Image in this repository:** [train/victorian/08.jpg](train/victorian/08.jpg)
- **Source:** [File:Labassa entrance front 01.jpg](https://commons.wikimedia.org/wiki/File:Labassa_entrance_front_01.jpg)
- **Author:** Rohanstorey
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Labassa
- **Why victorian:** Victorian Second Empire / Boom-style mansion (1890): mansard roof, ornate cast iron, arched loggias and heavy ornamental detailing typical of late Victorian Melbourne.

#### [`train/victorian/09.jpg`](train/victorian/09.jpg): Rippon Lea Estate (Melbourne, Australia)

- **Image in this repository:** [train/victorian/09.jpg](train/victorian/09.jpg)
- **Source:** [File:Rippon Lea west garden front.jpg](https://commons.wikimedia.org/wiki/File:Rippon_Lea_west_garden_front.jpg)
- **Author:** Rohanstorey
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Rippon_Lea_Estate
- **Why victorian:** Victorian polychrome brick mansion (1868-1887): Lombard Romanesque-influenced Victorian with colored brick banding, tower and asymmetrical massing.

#### [`train/victorian/10.jpg`](train/victorian/10.jpg): Osborne House (Isle of Wight, England)

- **Image in this repository:** [train/victorian/10.jpg](train/victorian/10.jpg)
- **Source:** [File:Osborne House 20180619-1.jpg](https://commons.wikimedia.org/wiki/File:Osborne_House_20180619-1.jpg)
- **Author:** Suicasmo
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Osborne_House
- **Why victorian:** Italianate Victorian royal residence (1845-1851) built for Queen Victoria: flat-roofed blocks, two Italianate towers (campanile style), loggias and terraces.

### Art Deco

#### [`train/art_deco/01.jpg`](train/art_deco/01.jpg): Fisher Building (Detroit, USA)

- **Image in this repository:** [train/art_deco/01.jpg](train/art_deco/01.jpg)
- **Source:** [File:Detroit December 2021 12 (Fisher Building).jpg](https://commons.wikimedia.org/wiki/File:Detroit_December_2021_12_(Fisher_Building).jpg)
- **Author:** Michael Barera
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Fisher_Building
- **Why art_deco:** Art Deco skyscraper (1928) by Albert Kahn: setback massing with a tall stepped central tower and strong vertical emphasis.

#### [`train/art_deco/02.jpg`](train/art_deco/02.jpg): Eastern Columbia Building (Los Angeles, USA)

- **Image in this repository:** [train/art_deco/02.jpg](train/art_deco/02.jpg)
- **Source:** [File:Eastern Columbia Tower - Los Angeles.jpg](https://commons.wikimedia.org/wiki/File:Eastern_Columbia_Tower_-_Los_Angeles.jpg)
- **Author:** Galkab
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Eastern_Columbia_Building
- **Why art_deco:** Art Deco skyscraper (1930): turquoise terracotta with gold trim, strong vertical piers, and a clock tower with sunburst motifs.

#### [`train/art_deco/03.jpg`](train/art_deco/03.jpg): Hoover Building (London, England)

- **Image in this repository:** [train/art_deco/03.jpg](train/art_deco/03.jpg)
- **Source:** [File:Hoover Building in Perivale.jpg](https://commons.wikimedia.org/wiki/File:Hoover_Building_in_Perivale.jpg)
- **Author:** Ethan Doyle White
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Hoover_Building
- **Why art_deco:** Art Deco factory (1932-1938) by Wallis, Gilbert and Partners: white facade with bright Egyptian-inspired color accents and streamlined horizontal wings.

#### [`train/art_deco/04.jpg`](train/art_deco/04.jpg): Park Hotel Shanghai (Shanghai, China)

- **Image in this repository:** [train/art_deco/04.jpg](train/art_deco/04.jpg)
- **Source:** [File:Shanghai Park Hotel 2007.jpg](https://commons.wikimedia.org/wiki/File:Shanghai_Park_Hotel_2007.jpg)
- **Author:** WiNG
- **License:** [CC BY 3.0](https://creativecommons.org/licenses/by/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Park_Hotel_Shanghai
- **Why art_deco:** Art Deco hotel (1934) by László Hudec: dark brick setback tower with strong vertical lines, once the tallest building in Asia.

#### [`train/art_deco/05.jpg`](train/art_deco/05.jpg): Cincinnati Union Terminal (Cincinnati, USA)

- **Image in this repository:** [train/art_deco/05.jpg](train/art_deco/05.jpg)
- **Source:** [File:CMC-Union Terminal.jpg](https://commons.wikimedia.org/wiki/File:CMC-Union_Terminal.jpg)
- **Author:** Ɱ
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Cincinnati_Union_Terminal
- **Why art_deco:** Art Deco railway terminal (1933): huge half-dome arch on a symmetrical facade, stepped wings and streamlined ornament.

#### [`train/art_deco/06.jpg`](train/art_deco/06.jpg): Buffalo City Hall (Buffalo, USA)

- **Image in this repository:** [train/art_deco/06.jpg](train/art_deco/06.jpg)
- **Source:** [File:View of Buffalo City Hall (cropped).jpg](https://commons.wikimedia.org/wiki/File:View_of_Buffalo_City_Hall_(cropped).jpg)
- **Author:** xiquinhosilva
- **License:** [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Buffalo_City_Hall
- **Why art_deco:** Art Deco city hall (1931): stepped setback tower with an octagonal crown and geometric, stylized ornament.

#### [`train/art_deco/07.jpg`](train/art_deco/07.jpg): Boston Avenue Methodist Church (Tulsa, USA)

- **Image in this repository:** [train/art_deco/07.jpg](train/art_deco/07.jpg)
- **Source:** [File:Boston Avenue Church, May 2022.jpg](https://commons.wikimedia.org/wiki/File:Boston_Avenue_Church,_May_2022.jpg)
- **Author:** David Brossard
- **License:** [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Boston_Avenue_Methodist_Church
- **Why art_deco:** Art Deco church (1929): tall stepped central tower, strong verticals and stylized geometric/floral ornament.

#### [`train/art_deco/08.jpg`](train/art_deco/08.jpg): Eros Cinema (Mumbai, India)

- **Image in this repository:** [train/art_deco/08.jpg](train/art_deco/08.jpg)
- **Source:** [File:Eros Cinema and Cambatta Building, Mumbai.jpg](https://commons.wikimedia.org/wiki/File:Eros_Cinema_and_Cambatta_Building,_Mumbai.jpg)
- **Author:** DesiBoy101
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Eros_Cinema
- **Why art_deco:** Art Deco cinema (1938) in Mumbai's Art Deco district (UNESCO site): rounded corner tower, stepped massing and cream/red facade.

#### [`train/art_deco/09.jpg`](train/art_deco/09.jpg): Manchester Unity Building (Melbourne, Australia)

- **Image in this repository:** [train/art_deco/09.jpg](train/art_deco/09.jpg)
- **Source:** [File:Manchester Unity Building Collins Street.jpg](https://commons.wikimedia.org/wiki/File:Manchester_Unity_Building_Collins_Street.jpg)
- **Author:** Rohanstorey
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Manchester_Unity_Building
- **Why art_deco:** Art Deco office building (1932), modeled on the Chicago Tribune Tower: vertical terracotta piers rising to a stepped, decorated tower.

#### [`train/art_deco/10.jpg`](train/art_deco/10.jpg): Daily Telegraph Building (London, England)

- **Image in this repository:** [train/art_deco/10.jpg](train/art_deco/10.jpg)
- **Source:** [File:Daily Telegraph Building (24438959395).jpg](https://commons.wikimedia.org/wiki/File:Daily_Telegraph_Building_(24438959395).jpg)
- **Author:** Tom Parnell from Scottish Borders, Scotland
- **License:** [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Daily_Telegraph_Building
- **Why art_deco:** Art Deco newspaper building (1928-1930), Fleet Street: giant flat pilasters, geometric ornament and a decorative central clock and bronze detailing.

### Brutalism

#### [`train/brutalism/01.jpg`](train/brutalism/01.jpg): Barbican Estate (London, England)

- **Image in this repository:** [train/brutalism/01.jpg](train/brutalism/01.jpg)
- **Source:** [File:1352667 II BARBICAN, John Trundle Court, Bunyan Court City of London London 20250613 0001.jpg](https://commons.wikimedia.org/wiki/File:1352667_II_BARBICAN,_John_Trundle_Court,_Bunyan_Court_City_of_London_London_20250613_0001.jpg)
- **Author:** Tilman2007
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Barbican_Estate
- **Why brutalism:** Brutalist housing estate (1965-1976) by Chamberlin, Powell and Bon: exposed hammered concrete, repetitive balconies and massive horizontal blocks.

#### [`train/brutalism/02.jpg`](train/brutalism/02.jpg): Boston City Hall (Boston, USA)

- **Image in this repository:** [train/brutalism/02.jpg](train/brutalism/02.jpg)
- **Source:** [File:Boston City Hall (54958978424).jpg](https://commons.wikimedia.org/wiki/File:Boston_City_Hall_(54958978424).jpg)
- **Author:** ajay_suresh
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Boston_City_Hall
- **Why brutalism:** Brutalist city hall (1968) by Kallmann McKinnell & Knowles: massive raw concrete with a heavy overhanging top and deep, repetitive window modules.

#### [`train/brutalism/03.jpg`](train/brutalism/03.jpg): Habitat 67 (Montreal, Canada)

- **Image in this repository:** [train/brutalism/03.jpg](train/brutalism/03.jpg)
- **Source:** [File:Habitat 67 2019 dllu 01.jpg](https://commons.wikimedia.org/wiki/File:Habitat_67_2019_dllu_01.jpg)
- **Author:** Dllu
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Habitat_67
- **Why brutalism:** Brutalist housing complex (1967) by Moshe Safdie: stacked precast concrete boxes, raw concrete surfaces.

#### [`train/brutalism/04.jpg`](train/brutalism/04.jpg): Geisel Library (San Diego, USA)

- **Image in this repository:** [train/brutalism/04.jpg](train/brutalism/04.jpg)
- **Source:** [File:Geisel Library, UCSD.jpg](https://commons.wikimedia.org/wiki/File:Geisel_Library,_UCSD.jpg)
- **Author:** belisario (Flickr)
- **License:** [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Geisel_Library
- **Why brutalism:** Brutalist library (1970) by William Pereira: board-formed concrete structure with massive angled piers supporting stepped upper floors.

#### [`train/brutalism/05.jpg`](train/brutalism/05.jpg): Royal National Theatre (London, England)

- **Image in this repository:** [train/brutalism/05.jpg](train/brutalism/05.jpg)
- **Source:** [File:The National Theatre, South Bank, London - geograph.org.uk - 1861458.jpg](https://commons.wikimedia.org/wiki/File:The_National_Theatre,_South_Bank,_London_-_geograph.org.uk_-_1861458.jpg)
- **Author:** Anthony O'Neil
- **License:** [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Royal_National_Theatre
- **Why brutalism:** Brutalist theatre (1967-1976) by Denys Lasdun: board-marked concrete terraces and fly towers with layered horizontal decks.

#### [`train/brutalism/06.jpg`](train/brutalism/06.jpg): Western City Gate (Belgrade, Serbia)

- **Image in this repository:** [train/brutalism/06.jpg](train/brutalism/06.jpg)
- **Source:** [File:Genex Tower 18.jpg](https://commons.wikimedia.org/wiki/File:Genex_Tower_18.jpg)
- **Author:** kallerna
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Western_City_Gate
- **Why brutalism:** Brutalist tower (1977) by Mihajlo Mitrović: two raw concrete towers linked by a bridge and capped with a revolving restaurant.

#### [`train/brutalism/07.jpg`](train/brutalism/07.jpg): Robarts Library (Toronto, Canada)

- **Image in this repository:** [train/brutalism/07.jpg](train/brutalism/07.jpg)
- **Source:** [File:Robarts Library with cherry blossoms, April 2024.jpg](https://commons.wikimedia.org/wiki/File:Robarts_Library_with_cherry_blossoms,_April_2024.jpg)
- **Author:** Jason Zhang
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Robarts_Library
- **Why brutalism:** Brutalist library (1973): triangular concrete mass with sharp angular forms and heavy exposed concrete (often called a 'concrete peacock').

#### [`train/brutalism/08.jpg`](train/brutalism/08.jpg): São Paulo Museum of Art (São Paulo, Brazil)

- **Image in this repository:** [train/brutalism/08.jpg](train/brutalism/08.jpg)
- **Source:** [File:Vista aérea de la Avenida Paulista de São Paulo 05.jpg](https://commons.wikimedia.org/wiki/File:Vista_a%C3%A9rea_de_la_Avenida_Paulista_de_S%C3%A3o_Paulo_05.jpg)
- **Author:** ProtoplasmaKid
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/S%C3%A3o_Paulo_Museum_of_Art
- **Why brutalism:** Brutalist museum (1968) by Lina Bo Bardi: concrete box suspended between two massive red concrete beams, raw structural expression.

#### [`train/brutalism/09.jpg`](train/brutalism/09.jpg): Sirius Building (Sydney, Australia)

- **Image in this repository:** [train/brutalism/09.jpg](train/brutalism/09.jpg)
- **Source:** [File:Sirius Sydney 04.jpg](https://commons.wikimedia.org/wiki/File:Sirius_Sydney_04.jpg)
- **Author:** Katherine Lu
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Sirius_Building
- **Why brutalism:** Brutalist public housing (1980): stacked precast concrete modules with raw concrete surfaces.

#### [`train/brutalism/10.jpg`](train/brutalism/10.jpg): 945 Madison Avenue (New York City, USA)

- **Image in this repository:** [train/brutalism/10.jpg](train/brutalism/10.jpg)
- **Source:** [File:MET Breuer (48377070386).jpg](https://commons.wikimedia.org/wiki/File:MET_Breuer_(48377070386).jpg)
- **Author:** Ajay Suresh from New York, NY, USA
- **License:** [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/945_Madison_Avenue
- **Why brutalism:** Brutalist museum (1966) by Marcel Breuer: inverted ziggurat of granite and concrete with few irregular windows and heavy, closed volume.

## Test set

40 photos, 5 per style. Never used for training or hyperparameter selection. 12 of the photos are buildings in Champaign-Urbana, Illinois (marked "Champaign-Urbana" below); the others are well-known buildings from around the world.

### Gothic

#### [`test/gothic/01.jpg`](test/gothic/01.jpg): Natural History Building (Urbana, Illinois, USA (UIUC campus)) (Champaign-Urbana)

- **Image in this repository:** [test/gothic/01.jpg](test/gothic/01.jpg)
- **Source:** [File:NaturalHistoryBuilding Urbana Illinois 4555.jpg](https://commons.wikimedia.org/wiki/File:NaturalHistoryBuilding_Urbana_Illinois_4555.jpg)
- **Author:** Dori
- **License:** [CC BY-SA 3.0 us](https://creativecommons.org/licenses/by-sa/3.0/us/deed.en)
- **Wikipedia:** https://en.wikipedia.org/wiki/Natural_History_Building
- **Why gothic:** Wikipedia infobox: High Victorian Gothic (a Gothic Revival variant).

#### [`test/gothic/02.jpg`](test/gothic/02.jpg): Notre-Dame de Paris (Paris, France)

- **Image in this repository:** [test/gothic/02.jpg](test/gothic/02.jpg)
- **Source:** [File:Notre-Dame de Paris, 4 October 2017.jpg](https://commons.wikimedia.org/wiki/File:Notre-Dame_de_Paris,_4_October_2017.jpg)
- **Author:** Ali Sabbagh
- **License:** [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en)
- **Wikipedia:** https://en.wikipedia.org/wiki/Notre-Dame_de_Paris
- **Why gothic:** French Gothic cathedral: flying buttresses, rose windows, pointed arches.

#### [`test/gothic/03.jpg`](test/gothic/03.jpg): Strasbourg Cathedral (Strasbourg, France)

- **Image in this repository:** [test/gothic/03.jpg](test/gothic/03.jpg)
- **Source:** [File:Strasbourg Cathedral Exterior - Diliff.jpg](https://commons.wikimedia.org/wiki/File:Strasbourg_Cathedral_Exterior_-_Diliff.jpg)
- **Author:** Diliff
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Strasbourg_Cathedral
- **Why gothic:** Rayonnant Gothic cathedral with a single openwork spire.

#### [`test/gothic/04.jpg`](test/gothic/04.jpg): Washington National Cathedral (Washington, D.C., USA)

- **Image in this repository:** [test/gothic/04.jpg](test/gothic/04.jpg)
- **Source:** [File:WashNatCathedralx1.jpg](https://commons.wikimedia.org/wiki/File:WashNatCathedralx1.jpg)
- **Author:** Duane Lempke
- **License:** [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en)
- **Wikipedia:** https://en.wikipedia.org/wiki/Washington_National_Cathedral
- **Why gothic:** Neo-Gothic cathedral (Gothic Revival).

#### [`test/gothic/05.jpg`](test/gothic/05.jpg): Tribune Tower (Chicago, Illinois, USA)

- **Image in this repository:** [test/gothic/05.jpg](test/gothic/05.jpg)
- **Source:** [File:Tribune Tower, Chicago, Illinois (9181667444) (cropped).jpg](https://commons.wikimedia.org/wiki/File:Tribune_Tower,_Chicago,_Illinois_(9181667444)_(cropped).jpg)
- **Author:** Ken Lund from Reno, Nevada, USA
- **License:** [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Tribune_Tower
- **Why gothic:** Neo-Gothic skyscraper (Gothic Revival).

### Romanesque

#### [`test/romanesque/01.jpg`](test/romanesque/01.jpg): Altgeld Hall (Urbana, Illinois, USA (UIUC campus)) (Champaign-Urbana)

- **Image in this repository:** [test/romanesque/01.jpg](test/romanesque/01.jpg)
- **Source:** [File:Altgeld Hall - UIUC - DSC09097.JPG](https://commons.wikimedia.org/wiki/File:Altgeld_Hall_-_UIUC_-_DSC09097.JPG)
- **Author:** Daderot
- **License:** Public domain
- **Wikipedia:** https://en.wikipedia.org/wiki/Altgeld_Hall
- **Why romanesque:** Wikipedia infobox: Richardsonian Romanesque.

#### [`test/romanesque/02.jpg`](test/romanesque/02.jpg): Champaign County Courthouse (Illinois) (Urbana, Illinois, USA) (Champaign-Urbana)

- **Image in this repository:** [test/romanesque/02.jpg](test/romanesque/02.jpg)
- **Source:** [File:Champaign County Courthouse Urbana Illinois from north.jpg](https://commons.wikimedia.org/wiki/File:Champaign_County_Courthouse_Urbana_Illinois_from_north.jpg)
- **Author:** Beyond My Ken
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Champaign_County_Courthouse_(Illinois)
- **Why romanesque:** Wikipedia article: Romanesque Revival courthouse (1901).

#### [`test/romanesque/03.jpg`](test/romanesque/03.jpg): Noyes Laboratory of Chemistry (Urbana, Illinois, USA (UIUC campus)) (Champaign-Urbana)

- **Image in this repository:** [test/romanesque/03.jpg](test/romanesque/03.jpg)
- **Source:** [File:William Albert Noyes Laboratory of Chemistry University of Illinois at Urbana-Champaign.jpg](https://commons.wikimedia.org/wiki/File:William_Albert_Noyes_Laboratory_of_Chemistry_University_of_Illinois_at_Urbana-Champaign.jpg)
- **Author:** Beyond My Ken
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Noyes_Laboratory_of_Chemistry
- **Why romanesque:** Wikipedia article: Romanesque Revival.

#### [`test/romanesque/04.jpg`](test/romanesque/04.jpg): Worms Cathedral (Worms, Germany)

- **Image in this repository:** [test/romanesque/04.jpg](test/romanesque/04.jpg)
- **Source:** [File:Worms Dom Ostfassade Vierung2005-05-27a.jpg](https://commons.wikimedia.org/wiki/File:Worms_Dom_Ostfassade_Vierung2005-05-27a.jpg)
- **Author:** nan
- **License:** [CC BY-SA 3.0](http://creativecommons.org/licenses/by-sa/3.0/)
- **Wikipedia:** https://en.wikipedia.org/wiki/Worms_Cathedral
- **Why romanesque:** Romanesque imperial cathedral.

#### [`test/romanesque/05.jpg`](test/romanesque/05.jpg): Abbey Church of Sainte-Foy (Conques, France)

- **Image in this repository:** [test/romanesque/05.jpg](test/romanesque/05.jpg)
- **Source:** [File:Conques JPG02.jpg](https://commons.wikimedia.org/wiki/File:Conques_JPG02.jpg)
- **Author:** Jean-Pol GRANDMONT
- **License:** [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Abbey_Church_of_Sainte-Foy
- **Why romanesque:** Romanesque pilgrimage church.

### Baroque

#### [`test/baroque/01.jpg`](test/baroque/01.jpg): St. Peter's Basilica (Vatican City)

- **Image in this repository:** [test/baroque/01.jpg](test/baroque/01.jpg)
- **Source:** [File:Basilica di San Pietro in Vaticano September 2015-1a.jpg](https://commons.wikimedia.org/wiki/File:Basilica_di_San_Pietro_in_Vaticano_September_2015-1a.jpg)
- **Author:** Alvesgaspar
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/St._Peter's_Basilica
- **Why baroque:** Renaissance/Baroque basilica; facade by Maderno (Baroque).

#### [`test/baroque/02.jpg`](test/baroque/02.jpg): Church of the Gesù (Rome, Italy)

- **Image in this repository:** [test/baroque/02.jpg](test/baroque/02.jpg)
- **Source:** [File:Jesus Church.jpg](https://commons.wikimedia.org/wiki/File:Jesus_Church.jpg)
- **Author:** Rione Colonna
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Church_of_the_Gesù
- **Why baroque:** Mother church of the Jesuits; its facade is considered the first truly Baroque facade.

#### [`test/baroque/03.jpg`](test/baroque/03.jpg): Zwinger (Dresden) (Dresden, Germany)

- **Image in this repository:** [test/baroque/03.jpg](test/baroque/03.jpg)
- **Source:** [File:2006-07-30 Zwinger dresden2.jpg](https://commons.wikimedia.org/wiki/File:2006-07-30_Zwinger_dresden2.jpg)
- **Author:** Stephan Czuratis (Jazz-face)
- **License:** [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5)
- **Wikipedia:** https://en.wikipedia.org/wiki/Zwinger_(Dresden)
- **Why baroque:** Baroque palace complex.

#### [`test/baroque/04.jpg`](test/baroque/04.jpg): St. Nicholas Church (Malá Strana) (Prague, Czech Republic)

- **Image in this repository:** [test/baroque/04.jpg](test/baroque/04.jpg)
- **Source:** [File:Praag, Tsjechië Aug 17, 2019 05-12-38 PM.jpeg](https://commons.wikimedia.org/wiki/File:Praag,_Tsjechi%C3%AB_Aug_17,_2019_05-12-38_PM.jpeg)
- **Author:** Bobby-John de Bot
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/St._Nicholas_Church_(Malá_Strana)
- **Why baroque:** High Baroque church.

#### [`test/baroque/05.jpg`](test/baroque/05.jpg): Belvedere, Vienna (Vienna, Austria)

- **Image in this repository:** [test/baroque/05.jpg](test/baroque/05.jpg)
- **Source:** [File:Palacio Belvedere, Viena, Austria, 2020-02-01, DD 93-95 HDR.jpg](https://commons.wikimedia.org/wiki/File:Palacio_Belvedere,_Viena,_Austria,_2020-02-01,_DD_93-95_HDR.jpg)
- **Author:** Diego Delso
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Belvedere,_Vienna
- **Why baroque:** Baroque palace complex.

### Neoclassical

#### [`test/neoclassical/01.jpg`](test/neoclassical/01.jpg): Inman Hotel (Champaign, Illinois, USA) (Champaign-Urbana)

- **Image in this repository:** [test/neoclassical/01.jpg](test/neoclassical/01.jpg)
- **Source:** [File:Exterior inman hotel champaign il us.jpg](https://commons.wikimedia.org/wiki/File:Exterior_inman_hotel_champaign_il_us.jpg)
- **Author:** Narasinha
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Inman_Hotel
- **Why neoclassical:** Wikipedia infobox: Classical Revival.

#### [`test/neoclassical/02.jpg`](test/neoclassical/02.jpg): Virginia State Capitol (Richmond, Virginia, USA)

- **Image in this repository:** [test/neoclassical/02.jpg](test/neoclassical/02.jpg)
- **Source:** [File:MJK50147 Virginia State Capitol.jpg](https://commons.wikimedia.org/wiki/File:MJK50147_Virginia_State_Capitol.jpg)
- **Author:** Martin Kraft
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Virginia_State_Capitol
- **Why neoclassical:** Neoclassical capitol designed by Thomas Jefferson after the Maison Carree.

#### [`test/neoclassical/03.jpg`](test/neoclassical/03.jpg): Bank of England (London, England)

- **Image in this repository:** [test/neoclassical/03.jpg](test/neoclassical/03.jpg)
- **Source:** [File:Bank-of-England.jpg](https://commons.wikimedia.org/wiki/File:Bank-of-England.jpg)
- **Author:** acediscovery
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Bank_of_England
- **Why neoclassical:** Neoclassical building (Soane / Baker).

#### [`test/neoclassical/04.jpg`](test/neoclassical/04.jpg): United States Supreme Court Building (Washington, D.C., USA)

- **Image in this repository:** [test/neoclassical/04.jpg](test/neoclassical/04.jpg)
- **Source:** [File:Panorama of United States Supreme Court Building at Dusk.jpg](https://commons.wikimedia.org/wiki/File:Panorama_of_United_States_Supreme_Court_Building_at_Dusk.jpg)
- **Author:** Joe Ravi
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/United_States_Supreme_Court_Building
- **Why neoclassical:** Neoclassical temple-front building.

#### [`test/neoclassical/05.jpg`](test/neoclassical/05.jpg): Brandenburg Gate (Berlin, Germany)

- **Image in this repository:** [test/neoclassical/05.jpg](test/neoclassical/05.jpg)
- **Source:** [File:Brandenburger Tor abends.jpg](https://commons.wikimedia.org/wiki/File:Brandenburger_Tor_abends.jpg)
- **Author:** Thomas Wolf, www.foto-tw.de
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Brandenburg_Gate
- **Why neoclassical:** Neoclassical monument.

### Georgian / Colonial Revival

#### [`test/georgian_colonial_revival/01.jpg`](test/georgian_colonial_revival/01.jpg): Illini Union (Urbana, Illinois, USA (UIUC campus)) (Champaign-Urbana)

- **Image in this repository:** [test/georgian_colonial_revival/01.jpg](test/georgian_colonial_revival/01.jpg)
- **Source:** [File:Illini Union University of Illinois front.jpg](https://commons.wikimedia.org/wiki/File:Illini_Union_University_of_Illinois_front.jpg)
- **Author:** Beyond My Ken
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Illini_Union
- **Why georgian_colonial_revival:** Wikipedia infobox: Colonial Revival (Georgian Revival).

#### [`test/georgian_colonial_revival/02.jpg`](test/georgian_colonial_revival/02.jpg): Main Library (University of Illinois Urbana-Champaign) (Urbana, Illinois, USA (UIUC campus)) (Champaign-Urbana)

- **Image in this repository:** [test/georgian_colonial_revival/02.jpg](test/georgian_colonial_revival/02.jpg)
- **Source:** [File:MainLibrary Urbana Illinois 4582.jpg](https://commons.wikimedia.org/wiki/File:MainLibrary_Urbana_Illinois_4582.jpg)
- **Author:** Dori
- **License:** [CC BY-SA 3.0 us](https://creativecommons.org/licenses/by-sa/3.0/us/deed.en)
- **Wikipedia:** https://en.wikipedia.org/wiki/Main_Library_(University_of_Illinois_Urbana-Champaign)
- **Why georgian_colonial_revival:** Wikipedia infobox: Georgian Revival.

#### [`test/georgian_colonial_revival/03.jpg`](test/georgian_colonial_revival/03.jpg): Lincoln Hall (University of Illinois Urbana-Champaign) (Urbana, Illinois, USA (UIUC campus)) (Champaign-Urbana)

- **Image in this repository:** [test/georgian_colonial_revival/03.jpg](test/georgian_colonial_revival/03.jpg)
- **Source:** [File:Lincoln Hall Building.JPG](https://commons.wikimedia.org/wiki/File:Lincoln_Hall_Building.JPG)
- **Author:** Kbastyr
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Lincoln_Hall_(University_of_Illinois_Urbana-Champaign)
- **Why georgian_colonial_revival:** Wikipedia infobox: Georgian Revival.

#### [`test/georgian_colonial_revival/04.jpg`](test/georgian_colonial_revival/04.jpg): Astronomical Observatory (University of Illinois Urbana-Champaign) (Urbana, Illinois, USA (UIUC campus)) (Champaign-Urbana)

- **Image in this repository:** [test/georgian_colonial_revival/04.jpg](test/georgian_colonial_revival/04.jpg)
- **Source:** [File:Astronomical Observatory University of Illinois at Urbana-Champaign from north.jpg](https://commons.wikimedia.org/wiki/File:Astronomical_Observatory_University_of_Illinois_at_Urbana-Champaign_from_north.jpg)
- **Author:** Beyond My Ken
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Astronomical_Observatory_(University_of_Illinois_Urbana-Champaign)
- **Why georgian_colonial_revival:** Wikipedia infobox: Colonial Revival.

#### [`test/georgian_colonial_revival/05.jpg`](test/georgian_colonial_revival/05.jpg): Mount Vernon (Fairfax County, Virginia, USA)

- **Image in this repository:** [test/georgian_colonial_revival/05.jpg](test/georgian_colonial_revival/05.jpg)
- **Source:** [File:West Face of Mansion, Mount Vernon, Near Alexandria, Virginia (2731038734).jpg](https://commons.wikimedia.org/wiki/File:West_Face_of_Mansion,_Mount_Vernon,_Near_Alexandria,_Virginia_(2731038734).jpg)
- **Author:** Ken Lund from Reno, Nevada, USA
- **License:** [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Mount_Vernon
- **Why georgian_colonial_revival:** Georgian / Palladian plantation house.

### Victorian

#### [`test/victorian/01.jpg`](test/victorian/01.jpg): Henry Ahrens House (Champaign, Illinois, USA) (Champaign-Urbana)

- **Image in this repository:** [test/victorian/01.jpg](test/victorian/01.jpg)
- **Source:** [File:Henry Ahrens House Corner View.JPG](https://commons.wikimedia.org/wiki/File:Henry_Ahrens_House_Corner_View.JPG)
- **Author:** Esvobod2
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Henry_Ahrens_House
- **Why victorian:** Wikipedia infobox: Queen Anne (Victorian).

#### [`test/victorian/02.jpg`](test/victorian/02.jpg): Nathan C. Ricker House (Urbana, Illinois, USA) (Champaign-Urbana)

- **Image in this repository:** [test/victorian/02.jpg](test/victorian/02.jpg)
- **Source:** [File:NathanRickerHouse Urbana Illinois 4428.jpg](https://commons.wikimedia.org/wiki/File:NathanRickerHouse_Urbana_Illinois_4428.jpg)
- **Author:** Dori
- **License:** [CC BY-SA 3.0 us](https://creativecommons.org/licenses/by-sa/3.0/us/deed.en)
- **Wikipedia:** https://en.wikipedia.org/wiki/Nathan_C._Ricker_House
- **Why victorian:** Wikipedia infobox: Queen Anne (Victorian).

#### [`test/victorian/03.jpg`](test/victorian/03.jpg): Painted ladies (San Francisco, California, USA)

- **Image in this repository:** [test/victorian/03.jpg](test/victorian/03.jpg)
- **Source:** [File:Painted Ladies San Francisco January 2013 panorama 2.jpg](https://commons.wikimedia.org/wiki/File:Painted_Ladies_San_Francisco_January_2013_panorama_2.jpg)
- **Author:** King of Hearts
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Painted_ladies
- **Why victorian:** Victorian and Edwardian houses (Postcard Row).

#### [`test/victorian/04.jpg`](test/victorian/04.jpg): Villa Montezuma (San Diego, California, USA)

- **Image in this repository:** [test/victorian/04.jpg](test/victorian/04.jpg)
- **Source:** [File:Villa Montezuma (San Diego, CA).jpg](https://commons.wikimedia.org/wiki/File:Villa_Montezuma_(San_Diego,_CA).jpg)
- **Author:** H. G. Hanekamp
- **License:** Public domain
- **Wikipedia:** https://en.wikipedia.org/wiki/Villa_Montezuma
- **Why victorian:** Queen Anne style Victorian mansion (1887).

#### [`test/victorian/05.jpg`](test/victorian/05.jpg): Mark Twain House (Hartford, Connecticut, USA)

- **Image in this repository:** [test/victorian/05.jpg](test/victorian/05.jpg)
- **Source:** [File:Mark Twain House & Museum (55618783510).jpg](https://commons.wikimedia.org/wiki/File:Mark_Twain_House_%26_Museum_(55618783510).jpg)
- **Author:** ajay_suresh
- **License:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Mark_Twain_House
- **Why victorian:** High Victorian Gothic / Stick style house (Victorian era).

### Art Deco

#### [`test/art_deco/01.jpg`](test/art_deco/01.jpg): Champaign City Building (Champaign, Illinois, USA) (Champaign-Urbana)

- **Image in this repository:** [test/art_deco/01.jpg](test/art_deco/01.jpg)
- **Source:** [File:City Building Champaign Illinois from west.jpg](https://commons.wikimedia.org/wiki/File:City_Building_Champaign_Illinois_from_west.jpg)
- **Author:** Beyond My Ken
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Champaign_City_Building
- **Why art_deco:** Wikipedia infobox: Art Deco.

#### [`test/art_deco/02.jpg`](test/art_deco/02.jpg): Empire State Building (New York City, USA)

- **Image in this repository:** [test/art_deco/02.jpg](test/art_deco/02.jpg)
- **Source:** [File:Empire State Building (aerial view).jpg](https://commons.wikimedia.org/wiki/File:Empire_State_Building_(aerial_view).jpg)
- **Author:** Sam Valadi
- **License:** Public domain
- **Wikipedia:** https://en.wikipedia.org/wiki/Empire_State_Building
- **Why art_deco:** Art Deco skyscraper.

#### [`test/art_deco/03.jpg`](test/art_deco/03.jpg): Chicago Board of Trade Building (Chicago, Illinois, USA)

- **Image in this repository:** [test/art_deco/03.jpg](test/art_deco/03.jpg)
- **Source:** [File:Chicago Board Of Trade Building.jpg](https://commons.wikimedia.org/wiki/File:Chicago_Board_Of_Trade_Building.jpg)
- **Author:** Joe Ravi (Shutterstock iStock Dreamstime)
- **License:** [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Chicago_Board_of_Trade_Building
- **Why art_deco:** Art Deco skyscraper.

#### [`test/art_deco/04.jpg`](test/art_deco/04.jpg): Guardian Building (Detroit, Michigan, USA)

- **Image in this repository:** [test/art_deco/04.jpg](test/art_deco/04.jpg)
- **Source:** [File:Guardian Building 2025.jpg](https://commons.wikimedia.org/wiki/File:Guardian_Building_2025.jpg)
- **Author:** WMrapids
- **License:** [CC0](http://creativecommons.org/publicdomain/zero/1.0/deed.en)
- **Wikipedia:** https://en.wikipedia.org/wiki/Guardian_Building
- **Why art_deco:** Art Deco skyscraper.

#### [`test/art_deco/05.jpg`](test/art_deco/05.jpg): Marine Building (Vancouver, Canada)

- **Image in this repository:** [test/art_deco/05.jpg](test/art_deco/05.jpg)
- **Source:** [File:MNP Tower 2015.jpg](https://commons.wikimedia.org/wiki/File:MNP_Tower_2015.jpg)
- **Author:** Klazu
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Marine_Building
- **Why art_deco:** Art Deco skyscraper.

### Brutalism

#### [`test/brutalism/01.jpg`](test/brutalism/01.jpg): Trellick Tower (London, England)

- **Image in this repository:** [test/brutalism/01.jpg](test/brutalism/01.jpg)
- **Source:** [File:Trellick Tower front view (colour brightness adjust).jpg](https://commons.wikimedia.org/wiki/File:Trellick_Tower_front_view_(colour_brightness_adjust).jpg)
- **Author:** Ethan Nunn
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Trellick_Tower
- **Why brutalism:** Brutalist residential tower (Goldfinger).

#### [`test/brutalism/02.jpg`](test/brutalism/02.jpg): Balfron Tower (London, England)

- **Image in this repository:** [test/brutalism/02.jpg](test/brutalism/02.jpg)
- **Source:** [File:Balfron tower.jpg](https://commons.wikimedia.org/wiki/File:Balfron_tower.jpg)
- **Author:** Graeme Maclean
- **License:** [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Balfron_Tower
- **Why brutalism:** Brutalist residential tower (Goldfinger).

#### [`test/brutalism/03.jpg`](test/brutalism/03.jpg): Rudolph Hall (New Haven, Connecticut, USA)

- **Image in this repository:** [test/brutalism/03.jpg](test/brutalism/03.jpg)
- **Source:** [File:Rudolph Hall.png](https://commons.wikimedia.org/wiki/File:Rudolph_Hall.png)
- **Author:** Ɱ
- **License:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Rudolph_Hall
- **Why brutalism:** Brutalist Yale Art and Architecture Building (Paul Rudolph).

#### [`test/brutalism/04.jpg`](test/brutalism/04.jpg): J. Edgar Hoover Building (Washington, D.C., USA)

- **Image in this repository:** [test/brutalism/04.jpg](test/brutalism/04.jpg)
- **Source:** [File:FBI Headquarters - J. Edgar Hoover Building (53840035941) b.jpg](https://commons.wikimedia.org/wiki/File:FBI_Headquarters_-_J._Edgar_Hoover_Building_(53840035941)_b.jpg)
- **Author:** File:FBI Headquarters - J. Edgar Hoover Building (53840035941).jpg: ajay_suresh derivative work: Georgfotoart
- **License:** [CC BY 2.0](https://creativecommons.org/licenses/by/2.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/J._Edgar_Hoover_Building
- **Why brutalism:** Brutalist FBI headquarters.

#### [`test/brutalism/05.jpg`](test/brutalism/05.jpg): Preston bus station (Preston, England)

- **Image in this repository:** [test/brutalism/05.jpg](test/brutalism/05.jpg)
- **Source:** [File:Preston bus station 232-26.jpg](https://commons.wikimedia.org/wiki/File:Preston_bus_station_232-26.jpg)
- **Author:** Dr Greg
- **License:** [CC BY 3.0](https://creativecommons.org/licenses/by/3.0)
- **Wikipedia:** https://en.wikipedia.org/wiki/Preston_bus_station
- **Why brutalism:** Brutalist bus station.
