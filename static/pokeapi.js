async function getNewPkmnFromFetch() {
    const ObjectPkmn = await fetch("/pokeapi/api");
    console.log("Object : " + ObjectPkmn);
    const newPkmn = await ObjectPkmn.json();
    console.log("newPkmn : " + newPkmn);

    return newPkmn;
}




const pokeInfo = document.getElementById("pokeInfo");
const pokeBtn = document.getElementById("pokeBtn");
const pokeSprite = document.getElementById("pokeSprite");


pokeBtn.addEventListener("click", async () => {
    const response = await fetch("/pokeapi/api");
    const pokemon = await response.json();

    pokeInfo.textContent = pokemon.name;
    pokeSprite.src = pokemon.sprites.front_default;

    const typesContainer = document.createElement("div");
    typesContainer.id = "pokemon-types";


    pokemon.types.forEach(({ type }) => {
        const typeElement = document.createElement("span");
        typeElement.textContent = type.name;
        typesContainer.append(typeElement);
    });


    const oldContainer = document.getElementById("pokemon-types");
    if (oldContainer) {
        oldContainer.replaceWith(typesContainer);
    } 
    else {
        document.body.append(typesContainer);
    }
});
