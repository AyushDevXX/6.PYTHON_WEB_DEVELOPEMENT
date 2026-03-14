class employee {

    constructor(name, age){
        this.name = name;
        this.age = age;
    }


    func() {
        console.log(this.name);
    }

    arrow =()=>{
        console.log(this.age)
    }
}

let obj = new employee("ayush", 80)

// ye accessible nahi hai kyunki normal functions ke this ki value current context se decide hoti hai orr yaha current context vo object nahi hai kyunki yaha ham function ka refrence alag variable mai store karaa ke call kar rahe hai 
// let a = obj.func
// a()



// ye tareeka acccessible hai kyunki arrow functions lexical scoping follow karte hai orr yaha lexical scope class hai 
let b = obj.arrow
b()


