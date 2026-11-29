/* Plone 6.2 loads jQuery asynchronously, window.jQuery is set once its chunk is loaded.
   slick and slider.js need it when they run, load them once it is available. */
(function () {
  var baseUrl = document.currentScript.src.replace(/[^/]*$/, "");

  var load = function (filename, callback) {
    var script = document.createElement("script");
    script.src = baseUrl + filename;
    script.onload = callback || null;
    document.head.appendChild(script);
  };

  var loadWhenjQueryIsAvailable = function () {
    if (window.jQuery) {
      load("slick.min.js", function () { load("slider.js"); });
    } else {
      setTimeout(loadWhenjQueryIsAvailable, 50);
    }
  };

  loadWhenjQueryIsAvailable();
}());
