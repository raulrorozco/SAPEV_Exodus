const hamburguer = document.querySelector(".toggle-btn");
const toggler = document.querySelector("#icon");
hamburguer.addEventListener("click",function(){
    document.querySelector("#sidebar").classList.toggle("expand");
    toggler.classList.toggle("bx-chevrons-right");
    toggler.classList.toggle("bx-chevrons-left");
})
window.addEventListener('DOMContentLoaded', SidebarExpand);
window.addEventListener('resize',SidebarExpand)

function SidebarExpand(){
    if (window.innerWidth < 768) {
    document.querySelector("#sidebar").classList.remove("expand");
    toggler.classList.add("bx-chevrons-right");
    toggler.classList.remove("bx-chevrons-left");
  } else {
    document.querySelector("#sidebar").classList.add("expand");
    toggler.classList.remove("bx-chevrons-right");
    toggler.classList.add("bx-chevrons-left");
  }
}