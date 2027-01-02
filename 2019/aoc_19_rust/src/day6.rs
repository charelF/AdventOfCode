use std::io::Result;
use std::collections::HashMap;

pub fn run() -> Result<()> {
    let input = std::fs::read_to_string("src/input/6")?;
    let pairs = input.trim().lines().map(|line| line.split_once(')').unwrap());

    // We build and store the nodes inside the nodes lists, this is where they actually live
    let mut nodes: Vec<Node<'_>> = Vec::new();
    // And we find individual nodes using the node_index, which takes their string name and links to their position in nodes list
    let mut node_index: HashMap<&str, usize> = HashMap::new();
    
    // child orbits the parent
    for (parent_name, child_name) in pairs {
        // create a function to get or create new nodes as we encounter them and returns their index
        let mut get_or_create = | name | -> usize {
            // we use * to dereference the &mut usize or_insert_with returned
            *node_index.entry(name).or_insert_with(|| {
                // if the node is not yet in the index, then we create it as new node, name only, no relation yet, and insert it so we get the index
                let node = Node { value: name, parent: None, children: Vec::new() };
                nodes.push(node);
                nodes.len() - 1  // we return this index as thats where we inserted the node
            })
        };
        // first we insert or retrieve parent and child index from our datastructures
        let parent_index = get_or_create(parent_name);
        let child_index = get_or_create(child_name);
        // then we encode their relation
        nodes[parent_index].children.push(child_index);
        nodes[child_index].parent = Some(parent_index);
    }

    // for each node, need to count how many parents until we reach the node without parent
    let mut p1 = 0;
    for mut node in &nodes {
        while let Some(parent_index) = node.parent {
            node = &nodes[parent_index];
            p1 += 1;
        }
    }

    println!("p1: {p1:?}");

    Ok(())
}

struct Node<'a> {
    value: &'a str,
    parent: Option<usize>,
    children: Vec<usize>,
}

/* Learnings

Lifetime in rust = way of tracking how long a reference can be safely used.
If my struct stores a reference, it borrows a value that lives somewhere else.



[2]
&'a str    -> borrows text. A &str can refer to an entire String, a piece of it, or a string literal.
&'a String -> borrows a specific String object.


*/