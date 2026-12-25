(function(){var d=document,H=d.documentElement;H.classList.add("js");
var S=[].slice.call(d.querySelectorAll("section.lang")),L=[].slice.call(d.querySelectorAll(".top a"));
function act(id){var f=S.filter(function(s){return s.id===id})[0];if(!f)return false;
S.forEach(function(s){s.classList.toggle("on",s===f)});
L.forEach(function(a){a.setAttribute("aria-current",a.getAttribute("href")==="#"+id?"true":"false")});
L.forEach(function(a){if(a.getAttribute("aria-current")==="true"){var n=a.parentNode;n.scrollLeft=a.offsetLeft-(n.clientWidth-a.offsetWidth)/2}});H.lang=f.lang;d.title=f.getAttribute("data-title");return true}
function go(){var h=decodeURIComponent(location.hash.slice(1)),el=h&&d.getElementById(h);
var s=el&&el.closest("section.lang");if(s){act(s.id);if(s!==el)el.scrollIntoView();else scrollTo(0,0);return}
var n=(navigator.language||"en"),c=n.split("-")[0],m=/^zh/i.test(n)?"zh-Hans":c;
act(act(m)?m:"en")}
addEventListener("hashchange",go);go()})();
