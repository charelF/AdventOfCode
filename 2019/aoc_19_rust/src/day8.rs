use ndarray::Array3;
use std::io::Result;

pub fn run() -> Result<()> {
    let w: usize = 25;
    let h: usize = 6;

    // read_to_string reads the input into a String that owns it then.
    let input = std::fs::read_to_string("src/input/8")?;
    let input = input.trim_end();
    let d: usize = input.len() / (w * h);

    // The iterator borrows the String, into an iterator that allows to consume it as i32 values
    let iter = input.chars().map(|ch| ch.to_digit(10).unwrap() as i32);

    // Now we consume them into a vector (list) pixels that owns its buffer
    let pixels = iter.collect();

    // from_shape_vec takes ownership of the buffer and gives it a shape without copying.
    let arr =
        Array3::from_shape_vec((d, h, w), pixels).expect("pixel count must match the image shape");

    // So at this point, only arr and input own data, the others dont own it anymore
    // The line below is therefore illegal and fails with error: borrow of moved value: `pixels` - value borrowed here after move
    // println!("{pixels:?}");

    let p1 = arr
        .axis_iter(ndarray::Axis(0))
        // find the layer that contains the fewest 0 digits.
        .min_by_key(|layer| count(layer, 0))
        // On that layer, what is the number of 1 digits multiplied by the number of 2 digits?
        .map(|layer| count(&layer, 1) * count(&layer, 2));

    println!("p1: {p1:?}");

    // We reduce the image by reducing all the layers across depth to their first non transparent pixel
    let image = arr.map_axis(ndarray::Axis(0), reduce);

    // We write it to a file for inspection

    std::fs::write("src/output/8", render(&image))?;

    println!("p2: done");

    Ok(())
}

// count receives a reference to a 2D view (layer) and a digit, then iterates over the view to count occurences of the digit
fn count(layer: &ndarray::ArrayView2<'_, i32>, digit: i32) -> usize {
    layer.iter().filter(|&&pixel| pixel == digit).count()
}

// receives stack, which is a 1D view of numbers (pixels) along the depth of the array. The view borrows pixels from arr
// stack.iter() yields references to those pixels, copied then reads them such that find can compare.
fn reduce(stack: ndarray::ArrayView1<'_, i32>) -> i32 {
    stack.iter().copied().find(|&pixel| pixel != 2).unwrap_or(2)
}

// render receives a reference to an array (we could also do a view, but in this case we use the full array so a reference also works)
// and creates a string that is then filled by looping over the image
fn render(image: &ndarray::Array2<i32>) -> String {
    let mut text = String::new();
    for row in image.rows() {
        let line: String = row
            .iter()
            .map(|&pixel| if pixel == 1 { "██" } else { "  " })
            .collect();
        text.push_str(&line);
        text.push('\n');
    }
    text
}

/*
Learnings

usize is unsigned and matches the platform’s pointer width (usually 64 bits). Rust uses it for lengths and indices.

i32 is always 32 bits and can hold negative numbers.

In this day, we use usize for w,h,d because it matches input.len and its the type that ndarray expects


The render function signature reveals what it can do
    image: &Array2<i32>      -> borrows the image and lets render read pixels, but blocks writes
    image: &mut Array2<i32>  -> borrows image exclusively and lets us write to it. but the caller still owns it and sees the changes
    image: Array2<i32>       -> takes ownership of the image, the image is moved into the function. the caller loses ownership and can not use it anymore after. the function may return it though

Note that these parameter types decide only ownershipe. The function can clone/copy the array in any of the 3 cases.

*/
