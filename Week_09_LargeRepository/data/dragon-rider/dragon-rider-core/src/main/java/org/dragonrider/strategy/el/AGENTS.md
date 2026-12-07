# strategy/el

Flipping strategy driven by a boolean expression, such as `(A|B) & !C`.

## Files

- `ExpressionFlipStrategy.java` - strategy that evaluates the expression for a feature.
- `ExpressionParser.java` - parses the expression text into a tree.
- `ExpressionNode.java` - one node of the expression tree.
- `ExpressionOperator.java` - enum of the operators the parser accepts.
- `package-info.java` - package Javadoc.
