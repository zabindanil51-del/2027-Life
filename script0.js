
/* Restore the chosen appearance before the page is painted. */
(()=>{let saved='';try{saved=localStorage.getItem('lifeTheme')||''}catch(e){}if(!saved){try{saved=sessionStorage.getItem('lifeTheme')||''}catch(e){}}if(!saved){let m=document.cookie.match(/(?:^|; )lifeTheme=([^;]+)/);if(m)saved=decodeURIComponent(m[1])}if(['beige','white','black','graphite','forest','ocean','lavender','rose'].includes(saved))document.body.dataset.theme=saved})();
