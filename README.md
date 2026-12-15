Template Method + Factory Method.

Template Method defines a fixed preparation sequence in Juice.makeJuice(), while AppleJuice and OrangeJuice customize peeling and fruit preparation. Factory Method encapsulates object creation through JuiceFactory.createJuice() and its concrete factory subclasses. Grinder uses the factory interface rather than constructing concrete juice objects directly.

Template Method Pattern Intent: The Template Method pattern defines the skeleton of an algorithm in a base class and allows subclasses to modify specific steps without changing the overall sequence. Applicability: This pattern is suitable because different types of juice follow the same preparation process, but certain steps, such as peeling and preparing the fruit, differ depending on the fruit type. 

Responsibility: The abstract Juice class defines the common preparation sequence through the makeJuice() method. The concrete classes AppleJuice and OrangeJuice implement their specific preparation steps while reusing the common operations.

Factory Method Pattern Intent: The Factory Method pattern defines an interface for creating objects while allowing subclasses to decide which concrete objects to create. 

Applicability: This pattern is suitable because the Grinder needs to create different types of juice without depending directly on their concrete classes. Responsibility: The abstract JuiceFactory class declares the createJuice() method. The concrete factories AppleJuiceFactory and OrangeJuiceFactory are responsible for creating the corresponding juice objects. Collaboration Between Both Patterns The Factory Method pattern handles the creation of juice objects, while the Template Method pattern controls their preparation process. The Grinder uses the factory to obtain a juice object and calls its makeJuice() method. This combination reduces coupling, promotes code reuse and allows new juice types to be introduced without modifying the existing Grinder class or the common preparation algorithm.
