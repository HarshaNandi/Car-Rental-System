// script.js

// Example cars list (you can add more)
const cars = [
  { name: "Maruti Swift", type: "Hatchback", price: "₹1500/day" },
  { name: "Hyundai Creta", type: "SUV", price: "₹2500/day" },
  { name: "Honda City", type: "Sedan", price: "₹2000/day" },
  { name: "Toyota Innova", type: "MPV", price: "₹3000/day" }
];

// Function to display cars
function showCars() {
  const carList = document.getElementById("car-list");
  carList.innerHTML = "";

  cars.forEach((car) => {
    let div = document.createElement("div");
    div.classList.add("car-card");

    div.innerHTML = `
      <h4>${car.name}</h4>
      <p>Type: ${car.type}</p>
      <p>Price: ${car.price}</p>
      <button onclick="bookCar('${car.name}')">Book Now</button>
    `;

    carList.appendChild(div);
  });
}

// Function when user clicks book
function bookCar(carName) {
  alert("You selected " + carName + " 🚗. Booking demo only!");
}

// Run automatically when page loads
window.onload = showCars;