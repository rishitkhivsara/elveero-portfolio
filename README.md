# Elveero work portfolio

Live site: https://work.elveerobynamoh.in/

Static site (index.html + img/). Hosted on GitHub Pages from the main branch.

## Collections
Collections fill themselves from projects. Give a room a `coll` tag and its photos appear in that collection:
`{id:'cabin',coll:['cabins'],name:'Cabin',...}`. Current tags: kitchens, wardrobes, workstations, conference, cabins.
Videos are skipped. Standalone photos (not from a project) go in the collection's `items` list.

## Featured projects
The home page shows only the projects listed in `FEATURED` (6). All projects live on `#projects`, filtered by each project's `group` (Homes, Offices, Schools, Restaurants). Give every new project a `group`.
