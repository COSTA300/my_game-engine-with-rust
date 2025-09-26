use pyo3::prelude::*;

#[pyfunction]
fn render_sprite(name: &str, x: f32, y: f32) {
    // Placeholder: In real engine, render sprite at (x, y)
    println!("Rendering sprite '{}' at ({}, {})", name, x, y);
}

#[pyfunction]
fn check_collision(x1: f32, y1: f32, w1: f32, h1: f32, x2: f32, y2: f32, w2: f32, h2: f32) -> bool {
    // Simple AABB collision
    !(x1 + w1 < x2 || x2 + w2 < x1 || y1 + h1 < y2 || y2 + h2 < y1)
}

#[pyfunction]
fn handle_event(event: &str) {
    println!("Handling event: {}", event);
}

#[pyfunction]
fn get_input(key: &str) -> bool {
    // Placeholder: Always returns false
    false
}

#[pymodule]
fn cally_core(_py: Python, m: &PyModule) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(render_sprite, m)?)?;
    m.add_function(wrap_pyfunction!(check_collision, m)?)?;
    m.add_function(wrap_pyfunction!(handle_event, m)?)?;
    m.add_function(wrap_pyfunction!(get_input, m)?)?;
    Ok(())
}
