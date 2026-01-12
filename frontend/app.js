const express = require("express");
const axios = require("axios");

const app = express();
app.set("view engine", "ejs");
app.use(express.urlencoded({ extended: true }));

// Case List
app.get("/cases", async (req, res) => {
  const response = await axios.get("http://localhost:8000/cases");
  res.render("cases", { cases: response.data });
});

// Case Create Page
app.get("/cases/new", (req, res) => {
  res.render("case_create");
});

// Case Detail Page
app.get("/cases/:id", async (req, res) => {
  const response = await axios.get(
    `http://localhost:8000/cases/${req.params.id}`
  );
  res.render("case_detail", { c: response.data });
});

app.listen(3000, () => {
  console.log("Frontend running on http://localhost:3000");
});
