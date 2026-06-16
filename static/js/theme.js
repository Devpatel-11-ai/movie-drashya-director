function setTheme(theme){document.documentElement.dataset.theme=theme;localStorage.setItem("theme",theme)}setTheme(localStorage.getItem("theme")||"dark");
