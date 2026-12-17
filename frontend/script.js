let explorebtn = document.getElementById("explorebtn");
let dropSelect = document.getElementById("dropSelect");

let mostMATCHImg = document.getElementById("mostMATCHImg");
let mostMatchRate = document.getElementById("mostMatchRate");
let mostMatchTitle = document.getElementById("mostMatchTitle");
let MostMatchDate = document.getElementById("MostMatchDate");
let MostMatchGenre = document.getElementById("MostMatchGenre");
let MostMatchTag = document.getElementById("MostMatchTag");
let lessSecond = document.getElementById("lessSecond");
let llessFirst = document.getElementById("lessFirst");
let lessmatch = document.getElementById("lessmatch");
let loadingIcon = document.getElementById("loadingIcon");
let movieContent = document.getElementById("movieContent");


// lesFirst lessmatch

// 🎬 FIXED CARD FUNCTION
async function createMovieCard(url, titleText, genreText) {

    const card = document.createElement("div");
    card.className = "group cursor-pointer";
    card.style.margin = "0px 10px 10px 10px";

    const imageWrapper = document.createElement("div");
    imageWrapper.className = "aspect-[2/3] rounded-xl overflow-hidden relative mb-4 bg-surface-container-high";

    const img = document.createElement("img");
    img.className = "w-full h-full object-cover transition-transform duration-500 group-hover:scale-110";
    img.src = url;
    img.alt = "movie poster";

    const overlay = document.createElement("div");
    overlay.className = "absolute inset-0 bg-black/20 group-hover:bg-transparent transition-colors";

    const hoverPanel = document.createElement("div");
    hoverPanel.className = "absolute bottom-4 left-4 right-4 translate-y-4 opacity-0 group-hover:translate-y-0 group-hover:opacity-100 transition-all duration-300";

    const glass = document.createElement("div");
    glass.className = "glass-overlay p-3 rounded-lg flex items-center justify-between";

    const playIcon = document.createElement("span");
    playIcon.className = "material-symbols-outlined text-primary";
    playIcon.textContent = "play_circle";

    const bookmarkIcon = document.createElement("span");
    bookmarkIcon.className = "material-symbols-outlined text-on-surface";
    bookmarkIcon.textContent = "bookmark_add";

    // ✅ FIXED VARIABLES
    const titleEl = document.createElement("h4");
    titleEl.className = "font-headline font-bold text-lg leading-tight uppercase tracking-tight";
    titleEl.textContent = titleText;

    const genreEl = document.createElement("p");
    genreEl.className = "text-secondary text-[10px] font-bold uppercase tracking-widest mt-1";
    genreEl.textContent = genreText;

    // 🧩 BUILD
    glass.appendChild(playIcon);
    glass.appendChild(bookmarkIcon);

    hoverPanel.appendChild(glass);

    imageWrapper.appendChild(img);
    imageWrapper.appendChild(overlay);
    imageWrapper.appendChild(hoverPanel);

    card.appendChild(imageWrapper);
    card.appendChild(titleEl);
    card.appendChild(genreEl);

    return card; // ✅ IMPORTANT
}


// 🚀 CLICK EVENT
explorebtn.onclick = async function(event) {

    loadingIcon.style.display = "block"; // Show loading icon
    // movieContent.style.display = "none"; // Hide movie content

    event.preventDefault();

    let movie = dropSelect.value;

    try {
        const response = await fetch(
            "https://movie-recommendation-api-xud9.onrender.com/recommend?movie_id=" + movie
        );

        const data = await response.json();

        console.log(data);

        // ✅ CLEAR OLD CARDS
        llessFirst.innerHTML = "";
        lessSecond.innerHTML = "";

        loadingIcon.style.display = "none"; // Hide loading icon
        // movieContent.style.display = "block"; // Show movie content

        for (let i = 0; i < data.recommendations.length - 1; i++) {

            let obj = data.recommendations[i];

            if (i === 0) {

                mostMatchRate.textContent =
                    Math.floor(obj.vote_average * 10) / 10 + " IMDB";

                mostMatchTitle.textContent = obj.original_title;

                MostMatchDate.textContent = obj.release_date ?
                    obj.release_date.split("-")[0] :
                    "";

                MostMatchGenre.textContent = Array.isArray(obj.genres) ?
                    obj.genres.slice(0, 2).join(" / ") :
                    "";

                MostMatchTag.textContent = obj.tagline || "";

                mostMATCHImg.src =
                    "https://image.tmdb.org/t/p/w500" + obj.poster_path;

            } else {

                const card = await createMovieCard(
                    "https://image.tmdb.org/t/p/w500" + obj.poster_path,
                    obj.original_title,
                    Array.isArray(obj.genres) ?
                    obj.genres.slice(0, 2).join(" / ") :
                    ""
                );

                if (i % 2 === 1) {
                    lessFirst.appendChild(card);
                } else {
                    lessSecond.appendChild(card);
                }
            }
        }

    } catch (error) {
        console.error("Error:", error);
    }
};




// let explorebtn = document.getElementById("explorebtn");
// let dropSelect = document.getElementById("dropSelect");

// let mostMATCHImg = document.getElementById("mostMATCHImg");
// let mostMatchRate = document.getElementById("mostMatchRate");
// let mostMatchTitle = document.getElementById("mostMatchTitle");
// let MostMatchDate = document.getElementById("MostMatchDate");
// let MostMatchGenre = document.getElementById("MostMatchGenre");
// let MostMatchTag = document.getElementById("MostMatchTag");

// let lessmatchContainer = document.querySelector("#lessmatch .inner");


// // 🎬 CREATE CARD
// function createMovieCard(url, titleText, genreText) {

//     const card = document.createElement("div");
//     card.className = "group cursor-pointer movie-card";

//     const imageWrapper = document.createElement("div");
//     imageWrapper.className = "aspect-[2/3] rounded-xl overflow-hidden relative mb-4 bg-gray-800";

//     const img = document.createElement("img");
//     img.className = "w-full h-full object-cover transition-transform duration-500 group-hover:scale-110";
//     img.src = url;

//     const overlay = document.createElement("div");
//     overlay.className = "absolute inset-0 bg-black/20 group-hover:bg-transparent";

//     const title = document.createElement("h4");
//     title.className = "font-bold text-sm uppercase";
//     title.textContent = titleText;

//     const genre = document.createElement("p");
//     genre.className = "text-gray-400 text-xs";
//     genre.textContent = genreText;

//     imageWrapper.appendChild(img);
//     imageWrapper.appendChild(overlay);

//     card.appendChild(imageWrapper);
//     card.appendChild(title);
//     card.appendChild(genre);

//     return card;
// }


// // 🚀 FETCH + RENDER
// explorebtn.onclick = async function(event) {

//     event.preventDefault();

//     let movie = dropSelect.value;

//     try {
//         const response = await fetch(`http://127.0.0.1:5000/recommend?movie_id=${movie}`);
//         const data = await response.json();

//         console.log(data);

//         // clear previous cards
//         lessmatchContainer.innerHTML = "";

//         let c = 0;

//         for (let obj of data.recommendations) {

//             if (c === 0) {

//                 mostMatchRate.textContent = (Math.floor(obj.vote_average * 10) / 10) + " IMDB";
//                 mostMatchTitle.textContent = obj.original_title;
//                 MostMatchDate.textContent = obj.release_date;
//                 MostMatchGenre.textContent = obj.genres.slice(0, 2).join(" / ");
//                 MostMatchTag.textContent = obj.tagline;

//                 mostMATCHImg.src = obj.poster_path;

//                 c++;

//             } else {

//                 const card = createMovieCard(
//                     obj.poster_path,
//                     obj.original_title,
//                     obj.genres.slice(0, 2).join(" / ")
//                 );

//                 lessmatchContainer.appendChild(card);
//             }
//         }

//     } catch (error) {
//         console.error("Error:", error);
//     }
// };