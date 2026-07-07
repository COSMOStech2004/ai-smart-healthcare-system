const patientName = document.getElementById("patientName");

const upcomingCount = document.getElementById("upcomingCount");

const completedCount = document.getElementById("completedCount");

const cancelledCount = document.getElementById("cancelledCount");

const recentAppointments = document.getElementById("recentAppointments");

async function loadDashboard() {

    try {

        const response = await getPatientDashboard();

        const data = await response.json();

        if (!response.ok) {

            alert(data.detail);

            return;

        }

        patientName.innerText = "Welcome, " + data.patient_name;

        upcomingCount.innerText = data.upcoming;

        completedCount.innerText = data.completed;

        cancelledCount.innerText = data.cancelled;

        recentAppointments.innerHTML = "";

        data.recent_appointments.forEach(function(appointment){

            recentAppointments.innerHTML += `

            <tr>

                <td>${appointment.doctor_name}</td>

                <td>${appointment.appointment_date}</td>

                <td>${appointment.appointment_time}</td>

                <td>${appointment.status}</td>

            </tr>

            `;

        });

    }

    catch(error){

        console.log(error);

        alert("Unable to load dashboard.");

    }

}

loadDashboard();