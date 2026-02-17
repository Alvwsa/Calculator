def divide(a, b):
    """
    Деление двух чисел.
    
    Parameters:
    a (float): делимое
    b (float): делитель
    
    Returns:
    float: результат деления или сообщение об ошибке при делении на ноль
    """
    try:
        if b == 0:
            return "Error: Division by zero"
        return a / b
    except Exception as e:
        return f"Error: {str(e)}"