const nav = document.querySelector("#sidebar");
const open = document.querySelector("#btnOpen");
const close = document.querySelector("#btnClose");

open.addEventListener("click",()=>{
    nav.classList.add("visible");
})

close.addEventListener("click",()=>{
    nav.classList.remove("visible");
})

