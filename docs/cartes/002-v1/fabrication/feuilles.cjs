// Le paquet natif reste celui de cette édition.
module.exports = require("../../../../outils/cartographie/feuilles.cjs")(
  require("@napi-rs/canvas"),
  require("./pinceaux.cjs"),
);
