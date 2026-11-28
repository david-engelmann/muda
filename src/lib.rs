//! `muda` audits a Git repository's non-merge commit history and emits a deterministic monthly
//! rework statement (`revert`, `fix-forward`, and `redone` commits) attributed to causing commits
//! and optionally priced in exact minor-unit decimal arithmetic.
//!
//! `muda` takes zero external or sibling Rust crate dependencies, reading Git history through a
//! scrubbed `git` subprocess ([`read_history`]) and never writing inside the repository it reads.
//!
//! ```text
//! let commits = muda::read_history(&repo_units)?;
//! let statement = muda::build_statement(&commits, &month_units)?;
//! let rates = muda::load_rates_bytes(card_bytes)?;
//! let priced = muda::price_statement(statement, &rates);
//! ```

pub mod card;
pub mod cli;
pub mod emit;
#[doc(hidden)]
pub mod helptext;
pub mod history;
#[doc(hidden)]
pub mod pyrepr;
#[doc(hidden)]
pub mod repr_table;
pub mod statement;
pub mod util;
pub mod value;

pub use history::{read_history, Commit, Fail};
pub use statement::{build_statement, load_rates_bytes, price_statement, Rates};
pub use value::{Text, Value};

/// Execute the `muda` command-line interface on a dedicated 512 MiB stack thread
/// and return the process exit code (`0`, `1`, or `2`).
pub fn run_cli() -> i32 {
    let child = std::thread::Builder::new()
        .stack_size(512 * 1024 * 1024)
        .spawn(crate::cli::run_cli)
        .expect("the CLI thread starts");
    child.join().unwrap_or(1)
}
