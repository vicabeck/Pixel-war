const express = require("express");
const http = require("http");
const { Server } = require("socket.io");
const fs = require("fs");
const path = require("path");

const app = express();
const server = http.createServer(app);
const io = new Server(server);

const PORT = process.env.PORT || 3000;

app.use(express.static("public"));
app.use(express.json());

const pixelFile = path.join(__dirname, "data", "pixels.json");

if (!fs.existsSync(pixelFile)) {
    fs.writeFileSync(pixelFile, JSON.stringify([]));
}

function loadPixels() {
    return JSON.parse(fs.readFileSync(pixelFile));
}

function savePixels(data) {
    fs.writeFileSync(pixelFile, JSON.stringify(data));
}

app.get("/pixels", (req, res) => {
    res.json(loadPixels());
});

app.post("/pixel", (req, res) => {
    const { x, y, color } = req.body;

    let pixels = loadPixels();

    pixels = pixels.filter(p => !(p.x === x && p.y === y));

    pixels.push({ x, y, color });

    savePixels(pixels);

    io.emit("update", { x, y, color });

    res.sendStatus(200);
});

server.listen(PORT, () => {
    console.log(`Servidor en puerto ${PORT}`);
});

app.post("/delete", (req, res) => {
    const { x, y, admin } = req.body;

    if (admin !== "asdfghvb") {
    return res.sendStatus(403);
    }

    let pixels = loadPixels();

    pixels = pixels.filter(p => !(p.x === x && p.y === y));

});