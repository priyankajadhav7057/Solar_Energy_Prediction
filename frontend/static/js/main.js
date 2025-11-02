// document.getElementById("predictForm").addEventListener("submit", async (e) => {
//   e.preventDefault();

//   const data = {
//     DC_POWER: parseFloat(document.getElementById("DC_POWER").value),
//     AC_POWER: parseFloat(document.getElementById("AC_POWER").value),
//     AMBIENT_TEMPERATURE: parseFloat(document.getElementById("AMBIENT_TEMPERATURE").value),
//     MODULE_TEMPERATURE: parseFloat(document.getElementById("MODULE_TEMPERATURE").value),
//     IRRADIATION: parseFloat(document.getElementById("IRRADIATION").value),
//     hour: parseInt(document.getElementById("hour").value),
//     month: parseInt(document.getElementById("month").value),
//     weekday: parseInt(document.getElementById("weekday").value)
//   };

//   const res = await fetch("/predict", {
//     method: "POST",
//     headers: { "Content-Type": "application/json" },
//     body: JSON.stringify(data),
//   });

//   const result = await res.json();
//   document.getElementById("result").textContent = `🌻 Predicted Yield: ${result.predicted_yield.toFixed(2)}`;
// });


// document.getElementById("predictForm").addEventListener("submit", async function (e) {
//   e.preventDefault();

//   const data = {
//     DC_POWER: parseFloat(document.getElementById("DC_POWER").value),
//     AC_POWER: parseFloat(document.getElementById("AC_POWER").value),
//     AMBIENT_TEMPERATURE: parseFloat(document.getElementById("AMBIENT_TEMPERATURE").value),
//     MODULE_TEMPERATURE: parseFloat(document.getElementById("MODULE_TEMPERATURE").value),
//     IRRADIATION: parseFloat(document.getElementById("IRRADIATION").value),
//     year: new Date().getFullYear(),
//     month: parseInt(document.getElementById("month").value),
//     day: new Date().getDate(),
//     hour: parseInt(document.getElementById("hour").value),
//     weekday: parseInt(document.getElementById("weekday").value)
//   };

//   try {
//     const response = await fetch("http://127.0.0.1:5000/predict", {
//       method: "POST",
//       headers: { "Content-Type": "application/json" },
//       body: JSON.stringify(data)
//     });

//     const result = await response.json();
//     if (result.status === "success") {
//       document.getElementById("result").innerText = `🌞 Predicted Yield: ${result.predicted_yield}`;
//     } else {
//       document.getElementById("result").innerText = `⚠️ Error: ${result.error}`;
//     }
//   } catch (err) {
//     document.getElementById("result").innerText = "❌ Could not connect to backend.";
//     console.error(err);
//   }
// });




document.getElementById("predictForm").addEventListener("submit", async (e) => {
  e.preventDefault();

  const data = {
    DC_POWER: parseFloat(document.getElementById("DC_POWER").value),
    AC_POWER: parseFloat(document.getElementById("AC_POWER").value),
    AMBIENT_TEMPERATURE: parseFloat(document.getElementById("AMBIENT_TEMPERATURE").value),
    MODULE_TEMPERATURE: parseFloat(document.getElementById("MODULE_TEMPERATURE").value),
    IRRADIATION: parseFloat(document.getElementById("IRRADIATION").value),
    // The model doesn't use year/day, so we can hSardcode them or get them from the current date.
    year: new Date().getFullYear(),
    day: new Date().getDate(),
    month: parseInt(document.getElementById("month").value),
    hour: parseInt(document.getElementById("hour").value),
    weekday: parseInt(document.getElementById("weekday").value),
  };

  try {
    const response = await fetch("http://127.0.0.1:5000/predict", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data),
    });

    const result = await response.json();

    if (result.status === "success") {
      document.getElementById("result").innerText =
        `Predicted Yield: ${result.predicted_yield} kWh`;
    } else {
      document.getElementById("result").innerText =
        `Error: ${result.error}`;
    }
  } catch (err) {
    document.getElementById("result").innerText = "⚠️ Backend not reachable!";
    console.error(err);
  }
});
