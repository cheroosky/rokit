#[tokio::main]
async fn main() {
    let args: Vec<String> = std::env::args().skip(1).collect();
    let code = rokit::system::run_interruptible(&args[0], &args[1..]).await.unwrap();
    std::process::exit(code);
}
