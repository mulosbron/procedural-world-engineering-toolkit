# Biome ecology

A biome becomes memorable when landscape, living things and daily life depend on each other.

## Landscape and water

Decide relief first: ravines, hills, cliffs or flat basin. It sets travel speed, vehicles and mounts. Then water: too much (stilts, boats, dikes), too little (cisterns, control over wells), enough, or unusual in its chemistry.

## Seasons

How much the year changes matters more than the average. Choose a calendar: four seasons, wet and dry, six seasons, or something set by orbit or magic. Strong change brings hibernation, migration, moulting, stored food and two sets of clothes. Add one regular event, such as a flood, a dust wind or an extreme tide.

## Food web

1. **Producers**: plants, algae, or something that lives on heat, radiation or magic.
2. **Plant eaters**: common.
3. **Small and mixed predators**: fewer.
4. **Top predators**: rare, with large territories.
5. **Decomposers**: close the loop.

Each level carries roughly a tenth of the energy of the one below. A valley full of dragons needs very many sheep, or a different source of energy. Top predators supply myths, heraldry and idioms.

## Daily life

| Topic | Question |
|---|---|
| Building | Which material is cheap here, and what must walls keep out? |
| Clothing | What do people wear at work, in the worst month, at a feast? |
| Goods | What leaves this region, and what must be brought in? |
| Danger | Which illness, animal or weather does every child learn about? |
| Senses | What does a stranger hear and smell first? |

Crops, animals and techniques often travel more easily along a latitude than across climates, because day length and seasons match. Mountains, deserts and politics can outweigh this.

## Dossier

```bash
python scripts/world_climate.py biome-scaffold --name "Siden Desert" --koppen BWh --elevation 350 --seasons "Dry and scorching" --water scarce
```

Fill in the few facts that a scene or quest will use. Give full profiles only to species that matter to the story and one line to the rest.

## Common mistakes

- Giant predators with nothing to eat.
- A kingdom with a single biome from border to border.
- Culture explained by climate alone. History, neighbours and belief shape it just as much.
