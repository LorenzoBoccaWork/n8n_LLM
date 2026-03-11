const axios = require("axios")

async function chiamataAPI() {

    try {

        const response = await axios.get(
            "https://jsonplaceholder.typicode.com/posts/1"
        )

        console.log("Risposta API:")
        console.log(response.data)

    } catch (errore) {

        console.log("Errore:", errore)

    }

}

chiamataAPI()